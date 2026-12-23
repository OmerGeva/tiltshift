//! Port of decodeOverview() in decode.ts: a city-wide mesh which never
//! participates in tile eviction. The ground is in painter's order.
use crate::Trig;
use crate::arena::{Arena, Buf};
use crate::earcut::earcut;
use crate::mesh::{Mesh, Point, UP, pack};
use crate::tile::{Reader, Tile, seal, stroke};

fn shell(m: &mut Mesh, arena: &Arena, (xy, holes, grid): (&[Point], &[u32], f64), height: f64, kind: u32) -> Option<()> {
    let (mut base, tall) = (m.count(), height != 0.0);
    for &[x, y] in xy {
        m.plain(x, y, 0.0, UP, kind);
        if tall { m.plain(x, y, height, UP, kind); }
    }
    if tall {
        let mut start = 0;
        for end in holes.iter().copied().chain([xy.len() as u32]) {
            for j in start..end {
                let (a, b) = (base + 2 * j, base + 2 * if j + 1 == end { start } else { j + 1 });
                m.raw(a, b, b + 1);
                m.raw(a, b + 1, a + 1);
            }
            start = end;
        }
        base += 1;
        m.buildings += 1;
    }
    let step = if tall { 2 } else { 1 };
    arena.scope(|scratch| {
        for t in earcut(scratch, xy, holes, grid)? {
            let [a, b, c] = t.map(|i| base + i * step);
            m.raw(a, b, c);
        }
        Some(())
    })
}

pub fn decode<'a>(arena: &'a Arena, trig: &Trig, input: &[u8]) -> Option<Tile<'a>> {
    let mut r = Reader { rest: input };
    if &r.array()? != b"BA01" { return None; }
    let (ground, groups, towers) = (r.u32()?, r.u32()?, r.u32()?);
    // Without terrain, so every height is as given.
    let mut m = Mesh::new(arena, None, true, input.len(), input.len() * 5 / 4);
    let mut xy = Buf::<Point>::with_capacity(arena, 256);
    let mut holes = Buf::<u32>::with_capacity(arena, 16);
    let mut split = 0;
    for i in 0..ground.checked_add(groups)? {
        let [kind, value] = r.array()?;
        let rings = r.u16()?;
        xy.clear();
        holes.clear();
        for ring in 0..rings {
            if ring > 0 { holes.push(xy.len() as u32); }
            let n = r.u16()? as usize;
            // An empty ring is an error in earcut, or a shape without one.
            if n == 0 { return None; }
            let (mut x, mut y) = (0.0, 0.0);
            for p in r.take(4 * n)?.as_chunks::<4>().0 {
                x += 4.0 * i16::from_le_bytes([p[0], p[1]]) as f64;
                y += 4.0 * i16::from_le_bytes([p[2], p[3]]) as f64;
                xy.push([x, y]);
            }
        }
        if rings == 0 { return None; }
        match kind {
            19 => stroke(&mut m, &xy, value as f64, 0.0, pack(19, if value > 14 { 1 } else { 4 }, 0, 0)),
            32 => {
                let look = pack(32 + if i % 7 == 1 { 2 } else { 0 }, i.wrapping_mul(179) & 255, 0, 0);
                shell(&mut m, arena, (&xy, &holes, 0.25), value as f64, look)?;
            }
            _ => shell(&mut m, arena, (&xy, &holes, 0.25), 0.0, kind as u32)?,
        }
        if i + 1 == ground { split = m.tris.len() as u32 * 3; }
    }
    for i in 0..towers {
        let (x, y) = (2.0 * r.i16()?, 2.0 * r.i16()?);
        let [height, w, h, angle] = r.array()?;
        let ([a, b], w, h) = (trig.half[angle as usize], w as f64, h as f64);
        let (u, v, l, t) = (a * w, b * w, -b * h, a * h);
        let ring = [[x - u - l, y - v - t], [x + u - l, y + v - t], [x + u + l, y + v + t], [x - u + l, y - v + t]];
        let style = if i % 3 == 0 { 1 } else if i % 2 == 1 { 3 } else { 4 };
        shell(&mut m, arena, (&ring, &[], 0.0), 2.0 * height as f64, pack(32 + style, i.wrapping_mul(137) & 255, 0, 0))?;
    }
    if !r.rest.is_empty() { return None; }
    // Water never reflects at this distance.
    m.wet = false;
    let result = seal(arena, m, None, None)?;
    Some(Tile { ground: split, ..result })
}
