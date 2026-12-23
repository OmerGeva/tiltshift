//! Port of heights() in visibility.ts: a small top-down height field for
//! label visibility and picking.
use crate::arena::Arena;
use crate::math::{ceil, floor, max, min, round};
use crate::mesh::Mesh;
use core::arch::wasm32::*;

pub struct Field<'a> {
    pub x: f64,
    pub y: f64,
    pub step: f64,
    pub top: f64,
    pub width: usize,
    pub height: usize,
    pub values: &'a [u16],
    pub owners: &'a [u16],
}

/// `spacing` is the least size of a cell.
pub fn heights<'a>(arena: &'a Arena, m: &Mesh, tris: &[[u32; 3]], spacing: f64, spans: &[[f32; 6]]) -> Option<Field<'a>> {
    let (mut lo, mut hi) = (f32x4_splat(f32::INFINITY), f32x4_splat(f32::NEG_INFINITY));
    for i in 0..m.count() {
        if matches!(m.kind(i), 0..32 | 111) { continue; }
        // The fourth lane is a normal.
        let p = m.position(i);
        lo = f32x4_pmin(lo, p);
        hi = f32x4_pmax(hi, p);
    }
    let [x, y, r, t] = [f32x4_extract_lane::<0>(lo), f32x4_extract_lane::<1>(lo), f32x4_extract_lane::<0>(hi), f32x4_extract_lane::<1>(hi)].map(f64::from);
    let top = f32x4_extract_lane::<2>(hi) as f64;
    if !top.is_finite() { return None; }
    let step = max(spacing, max(r - x, t - y) / 196.0);
    let width = 1 + floor((r - x) / step) as usize;
    let height = 1 + floor((t - y) / step) as usize;
    let values = arena.slice::<u16>(width * height);
    values.fill(0);
    let owners = arena.slice::<u16>(if spans.is_empty() { 0 } else { values.len() });
    owners.fill(0);
    let mut record = 0;
    let (corner, spacing) = (f64x2(x, y), f64x2_splat(step));
    for &t in tris {
        if m.kind(t[0]) < 32 { continue; }
        // Two corners of a wall share a point on the map, so it has no area.
        let [a, b, c] = t.map(|i| m.position(i));
        let [p, q, r] = [a, b, c].map(|p| u64x2_extract_lane::<0>(p));
        if p == q || q == r || p == r { continue; }
        let [a, b, c] = [a, b, c].map(|p| {
            f64x2_sub(f64x2_div(f64x2_sub(f64x2_promote_low_f32x4(p), corner), spacing), f64x2_splat(0.5))
        });
        let [[ax, ay], [bx, by], [cx, cy]] = [a, b, c].map(|p| [f64x2_extract_lane::<0>(p), f64x2_extract_lane::<1>(p)]);
        let (u, v, p, q) = (bx - ax, by - ay, cx - ax, cy - ay);
        let area = u * q - v * p;
        if area.abs() < 1e-5 { continue; }
        while record < spans.len() && t[0] >= spans[record][5] as u32 { record += 1; }
        let owner = if record < spans.len() && t[0] >= spans[record][4] as u32 { record as u16 + 1 } else { 0 };
        let (x0, x1) = (ceil(min(min(ax, bx), cx)) as i32, floor(max(max(ax, bx), cx)) as i32);
        let (y0, y1) = (ceil(min(min(ay, by), cy)) as i32, floor(max(max(ay, by), cy)) as i32);
        if x0 > x1 || y0 > y1 { continue; }
        let sign = if area < 0.0 { -1.0 } else { 1.0 };
        let [az, bz, cz] = t.map(|i| m.pos(i, 2));
        let (area2, zero, one) = (f64x2_splat(area), f64x2_splat(0.0), f64x2_splat(1.0));
        let (ax2, q2, v2) = (f64x2_splat(ax), f64x2_splat(q * sign), f64x2_splat(v * sign));
        let area2 = f64x2_mul(area2, f64x2_splat(sign));
        for j in y0..=y1 {
            let dy = j as f64 - ay;
            let (dyp, udy) = (f64x2_splat(dy * p * sign), f64x2_splat(u * dy * sign));
            let row = &mut values[j as usize * width..][x0 as usize..=x1 as usize];
            for (k, pair) in row.chunks_mut(2).enumerate() {
                let i = (x0 + 2 * k as i32) as f64;
                let dx = f64x2_sub(f64x2(i, i + 1.0), ax2);
                // Most cells are outside. The signs tell before any division.
                let s = f64x2_sub(f64x2_mul(dx, q2), dyp);
                let t = f64x2_sub(udy, f64x2_mul(v2, dx));
                let inside = v128_and(f64x2_ge(s, zero), f64x2_ge(t, zero));
                if !v128_any_true(inside) { continue; }
                let (s, t) = (f64x2_div(s, area2), f64x2_div(t, area2));
                let hits = i64x2_bitmask(v128_and(inside, f64x2_le(f64x2_add(s, t), one)));
                let z = f64x2_add(
                    f64x2_add(f64x2_splat(az), f64x2_mul(s, f64x2_splat(bz - az))),
                    f64x2_mul(t, f64x2_splat(cz - az)),
                );
                let z = [f64x2_extract_lane::<0>(z), f64x2_extract_lane::<1>(z)];
                for (n, cell) in pair.iter_mut().enumerate() {
                    if hits >> n & 1 == 0 { continue; }
                    // A typed array stores the low bits of an integer.
                    let level = round(z[n] * 10.0);
                    if level > *cell as f64 {
                        *cell = level as i64 as u16;
                        if !owners.is_empty() { owners[j as usize * width + x0 as usize + 2 * k + n] = owner; }
                    }
                }
            }
        }
    }
    Some(Field { x, y, step, top, width, height, values, owners })
}
