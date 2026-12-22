//! Port of wire.ts: expand BK02/BP02 columns to the canonical command stream.
//!
//! The JS sometimes reads or advances past a column and only fails in its final
//! consistency test. Cursors never move back, so failing at once is equivalent.
//! `None` is every rejection.
use crate::arena::Arena;
use core::slice::Iter;

const STRIDES: [usize; 9] = [1, 1, 8, 2, 2, 1, 1, 1, 1];
const HEADER: usize = 13 + 4 * STRIDES.len();

/// 16-bit values stored as all low bytes, then all high bytes.
struct Words<'a> {
    lo: Iter<'a, u8>,
    hi: Iter<'a, u8>,
}
impl<'a> Words<'a> {
    fn new(col: &'a [u8]) -> Self {
        let (lo, hi) = col.split_at(col.len() / 2);
        Self { lo: lo.iter(), hi: hi.iter() }
    }
    #[inline(always)]
    fn next(&mut self) -> Option<[u8; 2]> {
        Some([*self.lo.next()?, *self.hi.next()?])
    }
}

/// Split `n` bytes off the front of the output.
#[inline(always)]
fn take<'a>(out: &mut &'a mut [u8], n: usize) -> Option<&'a mut [u8]> {
    let (head, tail) = core::mem::take(out).split_at_mut_checked(n)?;
    *out = tail;
    Some(head)
}

#[inline(always)]
fn step(col: &mut Iter<u8>, long: &mut Iter<u8>) -> Option<i32> {
    let v = *col.next()? as i8;
    if v != -128 {
        return Some(v as i32);
    }
    Some(i16::from_le_bytes([*long.next()?, *long.next()?]) as i32)
}

struct Reader<'a> {
    out: &'a mut [u8],
    ops: Iter<'a, u8>,
    extra: &'a [u8],
    counts: Words<'a>,
    height: Words<'a>,
    refs: Iter<'a, u8>,
    dx: Iter<'a, u8>,
    dy: Iter<'a, u8>,
    long: Iter<'a, u8>,
    /// Quarter-unit buildings store halved deltas.
    building_shift: u32,
    /// The previous 256 distinct corners of this building.
    history: [[u8; 4]; 256],
    unique: usize,
}

impl Reader<'_> {
    #[inline(always)]
    fn extra(&mut self, n: usize) -> Option<&[u8]> {
        let (head, tail) = self.extra.split_at_checked(n)?;
        self.extra = tail;
        let out = take(&mut self.out, n)?;
        out.copy_from_slice(head);
        Some(out)
    }

    #[inline(always)]
    fn count(&mut self) -> Option<usize> {
        let v = self.counts.next()?;
        take(&mut self.out, 2)?.copy_from_slice(&v);
        Some(u16::from_le_bytes(v) as usize)
    }

    #[inline(always)]
    fn ring<const BUILDING: bool, const SLOPE: bool>(&mut self, cx: i32, cy: i32) -> Option<()> {
        let n = self.count()?;
        let shift = if BUILDING { self.building_shift } else { 0 };
        let (mut x, mut y) = (cx & !(shift as i32), cy & !(shift as i32));
        let size = if SLOPE { 6 } else { 4 };
        let out = take(&mut self.out, n * size)?;
        // Local cursors stay in registers.
        let (mut dx, mut dy) = (self.dx.clone(), self.dy.clone());
        for point in out.chunks_exact_mut(size) {
            let back = if BUILDING { *self.refs.next()? as usize } else { 0 };
            let corner = if back != 0 {
                if back > self.unique {
                    return None;
                }
                let c = self.history[(self.unique - back) & 255];
                x = i16::from_le_bytes([c[0], c[1]]) as i32;
                y = i16::from_le_bytes([c[2], c[3]]) as i32;
                c
            } else {
                x = x.wrapping_add(step(&mut dx, &mut self.long)? << shift);
                y = y.wrapping_add(step(&mut dy, &mut self.long)? << shift);
                let c = ((x as u32 & 0xffff) | (y as u32) << 16).to_le_bytes();
                if BUILDING {
                    self.history[self.unique & 255] = c;
                    self.unique += 1;
                }
                c
            };
            point[..4].copy_from_slice(&corner);
            if SLOPE {
                point[4..].copy_from_slice(&self.height.next()?);
            }
        }
        self.dx = dx;
        self.dy = dy;
        Some(())
    }

    fn outline<const BUILDING: bool, const SLOPE: bool>(&mut self, cx: i32, cy: i32) -> Option<()> {
        for _ in 0..self.count()? {
            self.ring::<BUILDING, SLOPE>(cx, cy)?;
        }
        Some(())
    }
}

/// Columns to commands. `input` starts with one of the two magic words.
pub fn unpack<'a>(arena: &'a Arena, input: &[u8]) -> Option<&'a [u8]> {
    if input.len() < HEADER {
        return None;
    }
    let u32_at = |i: usize| u32::from_le_bytes([input[i], input[i + 1], input[i + 2], input[i + 3]]);
    let size = u32_at(9) as usize;
    if !(9..=16 << 20).contains(&size) || size as u64 > input.len() as u64 * 4 {
        return None;
    }
    let mut cols = [&input[..0]; STRIDES.len()];
    let mut start = HEADER;
    for (i, stride) in STRIDES.into_iter().enumerate() {
        let stop = u32_at(13 + 4 * i) as usize;
        cols[i] = input.get(start..stop)?;
        if cols[i].len() % stride != 0 {
            return None;
        }
        start = stop;
    }
    if start != input.len() {
        return None;
    }
    let [ops, extra, meta, counts, height, refs, dx, dy, long] = cols;

    let result = arena.slice::<u8>(size);
    let (head, body) = result.split_at_mut(9);
    head.copy_from_slice(&input[..9]);
    head[3] = b'1';

    let mut r = Reader {
        out: body,
        ops: ops.iter(),
        extra,
        counts: Words::new(counts),
        height: Words::new(height),
        refs: refs.iter(),
        dx: dx.iter(),
        dy: dy.iter(),
        long: long.iter(),
        building_shift: (input[4] == 1) as u32,
        history: [[0; 4]; 256],
        unique: 0,
    };
    let buildings = meta.len() / 8;
    let mut building = 0;
    while !r.out.is_empty() {
        let op = [*r.ops.next()?, *r.ops.next()?];
        take(&mut r.out, 2)?.copy_from_slice(&op);
        match op[0] {
            1 | 6 => r.outline::<false, false>(0, 0)?,
            2 => {
                r.extra(3)?;
                r.ring::<false, false>(0, 0)?;
            }
            9 => {
                let slope = r.extra(3)?[2] & 32 != 0;
                r.extra(4)?;
                if slope {
                    r.ring::<false, true>(0, 0)?;
                } else {
                    r.ring::<false, false>(0, 0)?;
                }
            }
            3 => {
                if building >= buildings {
                    return None;
                }
                let m: [u8; 8] = core::array::from_fn(|k| meta[building + k * buildings]);
                building += 1;
                take(&mut r.out, 8)?.copy_from_slice(&m);
                let cx = i16::from_le_bytes([m[4], m[5]]) as i32;
                let cy = i16::from_le_bytes([m[6], m[7]]) as i32;
                r.unique = 0;
                for _ in 0..r.count()? {
                    let h = r.height.next()?;
                    take(&mut r.out, 2)?.copy_from_slice(&h);
                    if h == [0, 0] {
                        r.outline::<true, true>(cx, cy)?;
                    } else {
                        r.outline::<true, false>(cx, cy)?;
                    }
                }
            }
            4 => {
                r.extra(7)?;
            }
            5 => {
                let n = r.extra(7)?[6];
                r.extra(n as usize)?;
            }
            7 => {
                r.extra(14)?;
            }
            8 => {
                let n = r.count()?;
                r.extra(n * 3)?;
            }
            _ => return None,
        }
    }
    let done = r.extra.is_empty()
        && building == buildings
        && [&r.ops, &r.counts.lo, &r.height.lo, &r.refs, &r.dx, &r.dy, &r.long]
            .iter()
            .all(|c| c.as_slice().is_empty());
    done.then_some(result)
}
