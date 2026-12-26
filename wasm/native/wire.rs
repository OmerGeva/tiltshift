//! Native twin of compiler/wire.py, which compiler/optimize.py builds and runs.
//! Change both together, then run compare.py.
//!   wire encode|decode < frames > frames     a frame is a u32 length and its bytes
//! A refused tile becomes a frame of length 0xFFFFFFFF with no bytes.
use std::io::{Read, Write};

const OPS: usize = 0;
const EXTRA: usize = 1;
const META: usize = 2;
const COUNTS: usize = 3;
const HEIGHT: usize = 4;
const REF: usize = 5;
const DX: usize = 6;
const DY: usize = 7;
const LONG: usize = 8;
const STRIDED: [(usize, usize); 3] = [(META, 8), (COUNTS, 2), (HEIGHT, 2)];
const HEADER: usize = 49;
const MAX_BYTES: usize = 16 << 20;
const BAD: u32 = u32::MAX;

/// None is a refused tile.
type Res<T> = Option<T>;

fn u16_at(b: &[u8], i: usize) -> Res<u16> {
    Some(u16::from_le_bytes(b.get(i..i + 2)?.try_into().ok()?))
}
fn u32_at(b: &[u8], i: usize) -> Res<usize> {
    Some(u32::from_le_bytes(b.get(i..i + 4)?.try_into().ok()?) as usize)
}
fn pair_at(b: &[u8], i: usize) -> Res<(i32, i32)> {
    let p: [u8; 4] = b.get(i..i + 4)?.try_into().ok()?;
    Some((i16::from_le_bytes([p[0], p[1]]) as i32, i16::from_le_bytes([p[2], p[3]]) as i32))
}

/// The two directions of one traversal.
trait Side {
    fn more(&self) -> bool;
    /// Copy bytes between the tile and a column, and return where they are in the tile.
    fn copy(&mut self, column: usize, length: usize) -> Res<usize>;
    fn tile(&self) -> &[u8];
    fn ring(&mut self, op: u8, anchor: (i32, i32), corners: &mut Corners, varying: bool) -> Res<()>;
    fn count(&mut self) -> Res<usize> {
        let at = self.copy(COUNTS, 2)?;
        Some(u16_at(self.tile(), at)? as usize)
    }
}

/// The last 256 distinct corners of one building.
struct Corners {
    last: [(i32, i32); 256],
    unique: usize,
}

fn walk<S: Side>(s: &mut S) -> Res<()> {
    let mut corners = Corners { last: [(0, 0); 256], unique: 0 };
    while s.more() {
        let at = s.copy(OPS, 2)?;
        let op = s.tile()[at];
        match op {
            1 | 6 => {
                for _ in 0..s.count()? {
                    s.ring(op, (0, 0), &mut corners, false)?;
                }
            }
            2 | 9 => {
                let at = s.copy(EXTRA, 3)?;
                let profile = op == 9 && s.tile()[at + 2] & 32 != 0;
                if op == 9 {
                    // The profile bit is in the last byte of the first three.
                    s.copy(EXTRA, 4)?;
                }
                s.ring(op, (0, 0), &mut corners, profile)?;
            }
            3 => {
                let at = s.copy(META, 8)?;
                let anchor = pair_at(s.tile(), at + 4)?;
                corners.unique = 0;
                for _ in 0..s.count()? {
                    let at = s.copy(HEIGHT, 2)?;
                    let varying = u16_at(s.tile(), at)? == 0;
                    for _ in 0..s.count()? {
                        s.ring(op, anchor, &mut corners, varying)?;
                    }
                }
            }
            4 => {
                s.copy(EXTRA, 7)?;
            }
            5 => {
                let at = s.copy(EXTRA, 7)?;
                let n = s.tile()[at + 6] as usize;
                s.copy(EXTRA, n)?;
            }
            7 => {
                s.copy(EXTRA, 14)?;
            }
            8 => {
                let n = s.count()? * 3;
                s.copy(EXTRA, n)?;
            }
            _ => return None,
        }
    }
    Some(())
}

struct Encoder<'a> {
    raw: &'a [u8],
    i: usize,
    columns: &'a mut [Vec<u8>; 9],
}
impl Encoder<'_> {
    #[inline]
    fn delta(&mut self, column: usize, v: i32) {
        if (-127..=127).contains(&v) {
            self.columns[column].push(v as u8);
        } else {
            self.columns[column].push(128);
            self.columns[LONG].extend_from_slice(&(v as u16).to_le_bytes());
        }
    }
}
impl Side for Encoder<'_> {
    fn more(&self) -> bool {
        self.i < self.raw.len()
    }
    fn tile(&self) -> &[u8] {
        self.raw
    }
    #[inline]
    fn copy(&mut self, column: usize, length: usize) -> Res<usize> {
        let at = self.i;
        self.columns[column].extend_from_slice(self.raw.get(at..at + length)?);
        self.i += length;
        Some(at)
    }
    fn ring(&mut self, op: u8, anchor: (i32, i32), c: &mut Corners, varying: bool) -> Res<()> {
        let shift = (op == 3 && self.raw[4] == 1) as i32;
        let (mut x, mut y) = if shift == 1 { (anchor.0 & !1, anchor.1 & !1) } else { anchor };
        for _ in 0..self.count()? {
            let (a, b) = pair_at(self.raw, self.i)?;
            if shift == 1 && (a | b) & 1 != 0 {
                return None;
            }
            let mut back = 0;
            if op == 3 {
                back = (1..=c.unique.min(255)).find(|r| c.last[(c.unique - r) & 255] == (a, b)).unwrap_or(0);
                if back == 0 {
                    c.last[c.unique & 255] = (a, b);
                    c.unique += 1;
                }
                self.columns[REF].push(back as u8);
            }
            if back == 0 {
                self.delta(DX, (a - x) >> shift);
                self.delta(DY, (b - y) >> shift);
            }
            (x, y) = (a, b);
            self.i += 4;
            if varying {
                self.copy(HEIGHT, 2)?;
            }
        }
        Some(())
    }
}

struct Decoder<'a> {
    out: &'a mut [u8],
    i: usize,
    columns: [&'a [u8]; 9],
    cursor: [usize; 9],
}
impl Decoder<'_> {
    #[inline]
    fn byte(&mut self, column: usize) -> Res<u8> {
        let b = *self.columns[column].get(self.cursor[column])?;
        self.cursor[column] += 1;
        Some(b)
    }
    #[inline]
    fn step(&mut self, column: usize) -> Res<i32> {
        let v = self.byte(column)?;
        if v != 128 {
            return Some(v as i8 as i32);
        }
        let v = u16_at(self.columns[LONG], self.cursor[LONG])?;
        self.cursor[LONG] += 2;
        Some(v as i32)
    }
}
impl Side for Decoder<'_> {
    fn more(&self) -> bool {
        self.i < self.out.len()
    }
    fn tile(&self) -> &[u8] {
        self.out
    }
    #[inline]
    fn copy(&mut self, column: usize, length: usize) -> Res<usize> {
        let (at, j) = (self.i, self.cursor[column]);
        let from = self.columns[column].get(j..j + length)?;
        self.out.get_mut(at..at + length)?.copy_from_slice(from);
        self.cursor[column] += length;
        self.i += length;
        Some(at)
    }
    fn ring(&mut self, op: u8, anchor: (i32, i32), c: &mut Corners, varying: bool) -> Res<()> {
        let shift = (op == 3 && self.out[4] == 1) as i32;
        let (mut x, mut y) = if shift == 1 { (anchor.0 & !1, anchor.1 & !1) } else { anchor };
        for _ in 0..self.count()? {
            let back = if op == 3 { self.byte(REF)? as usize } else { 0 };
            if back != 0 {
                if back > c.unique {
                    return None;
                }
                (x, y) = c.last[(c.unique - back) & 255];
            } else {
                x = (x + (self.step(DX)? << shift)) as i16 as i32;
                y = (y + (self.step(DY)? << shift)) as i16 as i32;
                if op == 3 {
                    c.last[c.unique & 255] = (x, y);
                    c.unique += 1;
                }
            }
            let to = self.out.get_mut(self.i..self.i + 4)?;
            to[..2].copy_from_slice(&(x as i16).to_le_bytes());
            to[2..].copy_from_slice(&(y as i16).to_le_bytes());
            self.i += 4;
            if varying {
                self.copy(HEIGHT, 2)?;
            }
        }
        Some(())
    }
}

/// Buffers kept between tiles.
#[derive(Default)]
struct Work {
    columns: [Vec<u8>; 9],
}

fn encode(raw: &[u8], w: &mut Work, out: &mut Vec<u8>) -> Res<()> {
    if raw.len() < 9 || raw.len() > MAX_BYTES || !matches!(&raw[..4], b"BK01" | b"BP01") {
        return None;
    }
    w.columns.iter_mut().for_each(Vec::clear);
    walk(&mut Encoder { raw, i: 9, columns: &mut w.columns })?;
    out.extend_from_slice(&raw[..3]);
    out.push(b'2');
    out.extend_from_slice(&raw[4..9]);
    out.extend_from_slice(&(raw.len() as u32).to_le_bytes());
    let mut end = HEADER;
    for c in &w.columns {
        end += c.len();
        out.extend_from_slice(&(end as u32).to_le_bytes());
    }
    for (k, c) in w.columns.iter().enumerate() {
        match STRIDED.iter().find(|s| s.0 == k) {
            Some(&(_, n)) => (0..n).for_each(|i| out.extend(c.iter().skip(i).step_by(n))),
            None => out.extend_from_slice(c),
        }
    }
    Some(())
}

fn decode(data: &[u8], w: &mut Work, out: &mut Vec<u8>) -> Res<()> {
    if data.len() < 4 || !matches!(&data[..4], b"BK02" | b"BP02") {
        out.extend_from_slice(data);
        return Some(());
    }
    let size = u32_at(data, 9)?;
    if !(9..=MAX_BYTES).contains(&size) || data.len() < HEADER {
        return None;
    }
    let mut parts: [&[u8]; 9] = [&[]; 9];
    let mut from = HEADER;
    for (k, part) in parts.iter_mut().enumerate() {
        let to = u32_at(data, 13 + 4 * k)?;
        *part = data.get(from..to)?;
        from = to;
    }
    if from != data.len() {
        return None;
    }
    for (k, n) in STRIDED {
        let rows = parts[k].len() / n;
        if rows * n != parts[k].len() {
            return None;
        }
        let c = &mut w.columns[k];
        c.clear();
        c.resize(rows * n, 0);
        for i in 0..n {
            for (to, v) in c.iter_mut().skip(i).step_by(n).zip(&parts[k][i * rows..(i + 1) * rows]) {
                *to = *v;
            }
        }
    }
    for (k, _) in STRIDED {
        parts[k] = &w.columns[k];
    }
    let base = out.len();
    out.resize(base + size, 0);
    let tile = &mut out[base..];
    tile[..9].copy_from_slice(&data[..9]);
    tile[3] = b'1';
    let mut d = Decoder { out: tile, i: 9, columns: parts, cursor: [0; 9] };
    walk(&mut d)?;
    (d.i == size && d.cursor.iter().zip(&d.columns).all(|(n, c)| *n == c.len())).then_some(())
}

type Job = fn(&[u8], &mut Work, &mut Vec<u8>) -> Res<()>;

fn frames(all: &[u8]) -> Vec<&[u8]> {
    let (mut list, mut i) = (Vec::new(), 0);
    while i < all.len() {
        let n = u32_at(all, i).expect("frame");
        list.push(&all[i + 4..i + 4 + n]);
        i += 4 + n;
    }
    list
}

fn job(name: &str) -> Job {
    match name {
        "encode" => encode,
        "decode" => decode,
        _ => panic!("encode or decode"),
    }
}

fn main() {
    let run = job(&std::env::args().nth(1).expect("encode or decode"));
    let mut work = Work::default();
    let mut out = Vec::new();
    let mut all = Vec::new();
    std::io::stdin().read_to_end(&mut all).expect("input");
    for f in frames(&all) {
        let at = out.len();
        out.extend_from_slice(&[0; 4]);
        let n = match run(f, &mut work, &mut out) {
            Some(()) => (out.len() - at - 4) as u32,
            None => {
                out.truncate(at + 4);
                BAD
            }
        };
        out[at..at + 4].copy_from_slice(&n.to_le_bytes());
    }
    std::io::stdout().write_all(&out).expect("output");
}
