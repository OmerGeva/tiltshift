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
}

pub fn heights<'a>(arena: &'a Arena, m: &Mesh, tris: &[[u32; 3]], landmark: bool) -> Option<Field<'a>> {
    let (mut x, mut y) = (f64::INFINITY, f64::INFINITY);
    let (mut r, mut t, mut top) = (-x, -x, -x);
    for i in 0..m.count() {
        if matches!(m.kind(i), 0..32 | 111) { continue; }
        let [a, b, c] = [0, 1, 2].map(|k| m.pos(i, k));
        (x, r) = (min(x, a), max(r, a));
        (y, t) = (min(y, b), max(t, b));
        top = max(top, c);
    }
    if !top.is_finite() { return None; }
    let step = max(if landmark { 0.55 } else { 3.5 }, max(r - x, t - y) / 196.0);
    let width = 1 + floor((r - x) / step) as usize;
    let height = 1 + floor((t - y) / step) as usize;
    let values = arena.slice::<u16>(width * height);
    values.fill(0);
    for &t in tris {
        if m.kind(t[0]) < 32 { continue; }
        // Two corners of a wall share a point on the map, so it has no area.
        let [a, b, c] = t.map(|i| (m.pos(i, 0), m.pos(i, 1)));
        if a == b || b == c || a == c { continue; }
        let [[ax, ay], [bx, by], [cx, cy]] = [a, b, c].map(|(a, b)| [(a - x) / step - 0.5, (b - y) / step - 0.5]);
        let (u, v, p, q) = (bx - ax, by - ay, cx - ax, cy - ay);
        let area = u * q - v * p;
        if area.abs() < 1e-5 { continue; }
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
                    *cell = max(*cell as f64, round(z[n] * 10.0)) as i64 as u16;
                }
            }
        }
    }
    Some(Field { x, y, step, top, width, height, values })
}
