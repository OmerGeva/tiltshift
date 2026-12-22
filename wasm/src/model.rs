//! Port of decodeModel() in decode.ts. Index and swatch streams are
//! independent of the basemap. Axis deltas wrap in 16 bits and are rotated
//! into the city grid only after decoding.
use crate::State;
use crate::arena::{Arena, Buf};
use crate::math::min;
use crate::mesh::{Mesh, Vec3};
use crate::tile::{Reader, Tile, seal};

const HEADER: usize = 22;

fn short(b: &[u8], i: usize) -> i16 {
    i16::from_le_bytes([b[i], b[i + 1]])
}
/// A zigzag varint of up to three bytes.
#[inline(always)]
fn delta(r: &mut Reader) -> Option<i32> {
    let mut x = 0;
    for shift in [0, 7, 14] {
        let b = r.u8()? as i32;
        x |= (b & 127) << shift;
        if b & 128 == 0 { return Some(x >> 1 ^ -(x & 1)); }
    }
    None
}
/// Red, green and blue in the upper bytes.
fn rgb(v: u32) -> Vec3 {
    [8, 16, 24].map(|s| (v >> s & 255) as f64 / 255.0)
}

/// Position and turn of the model in the city.
struct Place {
    origin: Vec3,
    cs: f64,
    sn: f64,
}
impl Place {
    #[inline(always)]
    fn at(&self, dx: f64, dy: f64) -> [f64; 2] {
        let [x, y, _] = self.origin;
        [x + dx * self.cs - dy * self.sn, y + dx * self.sn + dy * self.cs]
    }
}

pub fn decode<'a>(arena: &'a Arena, state: &'a State, origin: Vec3, input: &[u8]) -> Option<Tile<'a>> {
    let terrain = state.relief[2].as_ref();
    let mut r = Reader { rest: input };
    let version = match &r.array()? {
        b"BM02" => 2,
        b"BM03" => 3,
        b"BM04" => 4,
        b"BM05" => 5,
        _ => return None,
    };
    let scale = r.u16()? as f64 / 1000.0;
    let (count, triangles) = (r.u32()? as usize, r.u32()? as usize);
    let [cs, sn] = [r.f32()?, r.f32()?];
    if count == 0 || triangles == 0 || count > 300_000 || triangles > 100_000
        || !(0.005..=1.0).contains(&scale)
        || !(cs + sn).is_finite() || (cs * cs + sn * sn - 1.0).abs() > 0.0001
        || HEADER + count * 6 + triangles * 7 > input.len()
    {
        return None;
    }
    let place = Place { origin, cs, sn };
    let mut m = Mesh::new(arena, terrain, false, triangles * 6, triangles);
    let base = origin[2] + m.ground(origin[0], origin[1]);

    let deltas = r.take(count * 6)?;
    let (dx, rest) = deltas.split_at(2 * count);
    let (dy, dz) = rest.split_at(2 * count);
    let mut points = Buf::<Vec3>::with_capacity(arena, count);
    let mut world = Buf::<Vec3>::with_capacity(arena, count);
    let [mut x, mut y, mut z] = [0i16; 3];
    for i in 0..count {
        x = x.wrapping_add(short(dx, 2 * i));
        y = y.wrapping_add(short(dy, 2 * i));
        z = z.wrapping_add(short(dz, 2 * i));
        let (dx, dy) = (x as f64, y as f64);
        let [px, py] = [origin[0] + scale * (dx * cs - dy * sn), origin[1] + scale * (dx * sn + dy * cs)];
        let pz = scale * z as f64;
        points.push([px, py, pz]);
        let sunk = pz.abs() <= 0.1 && terrain.is_some();
        let foot = if sunk { min(base, m.ground(px, py) - 0.3) } else { base };
        world.push([px, py, foot + pz]);
    }

    let colors = r.take(triangles * 4)?;
    // Corners of curved surfaces, by point and material.
    let mut curved = Buf::<[u32; 2]>::new(arena);
    let (mut a, mut row) = (0i32, None);
    for color in colors.as_chunks::<4>().0 {
        a += delta(&mut r)?;
        let (b, c) = (a + delta(&mut r)?, a + delta(&mut r)?);
        let s = u32::from_le_bytes(*color);
        let kind = s & 127;
        let known = matches!(kind, 64..=95 | 110..=112) && kind != 79;
        let ids = [a, b, c].map(|i| i as u32 as usize);
        if !known || ids.iter().any(|i| *i >= count) { return None; }
        if s & 255 != 89 { row = None; }
        if s & 128 == 0 {
            let [p, q, t] = ids.map(|i| world[i]);
            let first = m.face(p, q, t, s);
            if kind == 89 {
                // One quad per row instead of one mesh per chair.
                if row == Some((a, b)) {
                    m.chairs(first - 3);
                    row = None;
                } else {
                    row = Some((a, c));
                }
            }
            if (85..=88).contains(&kind) {
                for (j, i) in ids.iter().enumerate() { curved.push([*i as u32 * 4 + kind - 85, first + j as u32]); }
            }
            continue;
        }
        let mut corners = ids.map(|i| points[i]);
        let flat = corners[0][2] == corners[1][2] && corners[1][2] == corners[2][2];
        if !flat {
            for p in &mut corners { p[2] += m.ground(p[0], p[1]); }
        }
        let [p, q, t] = corners;
        m.drape = flat;
        m.face(p, q, t, s & !128);
        m.drape = false;
        if m.broken { return None; }
    }

    let mut lights = Buf::new(arena);
    let n = r.u16()? as usize;
    if n > 2048 { return None; }
    for _ in 0..n {
        let [x, y] = place.at(scale * r.i16()?, scale * r.i16()?);
        let (dz, radius, color) = (scale * r.i16()?, r.i16()? / 10.0, r.u32()?);
        let z = dz + if color & 1 != 0 { m.ground(x, y) } else { base };
        let [red, green, blue] = rgb(color);
        lights.push([x, y, z, radius, red, green, blue].map(|v| v as f32));
    }
    if version > 2 {
        let n = r.u16()?;
        if n > 8192 { return None; }
        for _ in 0..n {
            let [x, y] = place.at(scale * r.i16()?, scale * r.i16()?);
            let (dz, height) = (scale * r.i16()?, r.u16()? as f64 / 100.0);
            let [kind, form, seed] = r.array()?;
            let tree = kind as usize & 127;
            if tree > 2 || height <= 0.0 || height > 100.0 || form > 6 { return None; }
            let ground = if kind & 128 != 0 { m.ground(x, y) } else { base };
            let [c, s] = state.trig.seed[seed as usize];
            let row = [x, y, height, seed as f64 + form as f64 * 256.0, c, s, ground + dz - 0.14];
            m.objects[tree].push(row.map(|v| v as f32));
        }
    }
    let mut wires = Buf::new(arena);
    if version > 3 {
        let n = r.u16()? as usize;
        if n == 0 || n > 16384 || r.rest.len() != n * 18 { return None; }
        // A reusable strip followed by one instance per line segment.
        for v in [-1.0, 0.0, 1.0, 0.0, -1.0, 1.0, 1.0, 1.0] { wires.push(v); }
        let columns = if version == 5 { r.take(n * 12)? } else { &[] };
        let mut ends = [0i16; 6];
        for j in 0..n {
            for (k, v) in ends.iter_mut().enumerate() {
                // The sum wraps across the signed boundary, even where two
                // endpoints are farther apart than a signed delta.
                *v = if version == 5 { v.wrapping_add(short(columns, 2 * (n * k + j))) } else { r.i16()? as i16 };
            }
            for end in ends.as_chunks::<3>().0 {
                let [x, y, z] = end.map(|v| scale * v as f64);
                let [x, y] = place.at(x, y);
                for v in [x, y, base + z] { wires.push(v as f32); }
            }
            let (radius, color) = (r.u16()?, r.u32()?);
            let kind = color & 255;
            if radius == 0 || radius > 2000 || !(64..=95).contains(&kind) || kind == 79 { return None; }
            let [red, green, blue] = rgb(color);
            let shine = match kind {
                65 | 69 => 1.0,
                71 | 77 => 0.68,
                _ => 0.0,
            };
            for v in [radius as f64 * 0.001, red, green, blue, shine] { wires.push(v as f32); }
        }
    }
    if !r.rest.is_empty() { return None; }

    smooth(arena, &mut m, &curved, count * 4);
    let result = seal(arena, m, Some(0.55), None)?;
    let mut objects = result.objects;
    objects[7] = lights.finish();
    Some(Tile { objects, wires: wires.finish(), ..result })
}

/// Soften each group of corners with the same key, of which there are `keys`.
fn smooth(arena: &Arena, m: &mut Mesh, corners: &[[u32; 2]], keys: usize) {
    if corners.is_empty() { return; }
    arena.scope(|scratch| {
        // Count, then place: a group ends where the next one starts.
        let ends = scratch.slice::<u32>(keys + 1);
        ends.fill(0);
        for [key, _] in corners { ends[*key as usize + 1] += 1; }
        let mut sum = 0;
        for n in ends.iter_mut() {
            sum += *n;
            *n = sum;
        }
        let ids = scratch.slice::<u32>(corners.len());
        for [key, id] in corners {
            let at = &mut ends[*key as usize];
            ids[*at as usize] = *id;
            *at += 1;
        }
        let mut start = 0;
        for end in ends[..keys].iter() {
            m.soften(&ids[start..*end as usize]);
            start = *end as usize;
        }
    });
}
