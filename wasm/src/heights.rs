//! Port of heights() in visibility.ts: a small top-down height field for
//! label visibility and picking.
use crate::arena::Arena;
use crate::math::{ceil, floor, max, min, round};
use crate::mesh::Mesh;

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
        let [[ax, ay], [bx, by], [cx, cy]] = t.map(|i| [(m.pos(i, 0) - x) / step - 0.5, (m.pos(i, 1) - y) / step - 0.5]);
        let (u, v, p, q) = (bx - ax, by - ay, cx - ax, cy - ay);
        let area = u * q - v * p;
        if area.abs() < 1e-5 { continue; }
        let (x0, x1) = (ceil(min(min(ax, bx), cx)) as i32, floor(max(max(ax, bx), cx)) as i32);
        let (y0, y1) = (ceil(min(min(ay, by), cy)) as i32, floor(max(max(ay, by), cy)) as i32);
        if x0 > x1 || y0 > y1 { continue; }
        let [az, bz, cz] = t.map(|i| m.pos(i, 2));
        for j in y0..=y1 {
            let dy = j as f64 - ay;
            for i in x0..=x1 {
                let dx = i as f64 - ax;
                let s = (dx * q - dy * p) / area;
                let t = (u * dy - v * dx) / area;
                if s < 0.0 || t < 0.0 || s + t > 1.0 { continue; }
                let z = az + s * (bz - az) + t * (cz - az);
                let cell = &mut values[(j * width as i32 + i) as usize];
                // A typed array stores the low bits of an integer.
                *cell = max(*cell as f64, round(z * 10.0)) as i64 as u16;
            }
        }
    }
    Some(Field { x, y, step, top, width, height, values })
}
