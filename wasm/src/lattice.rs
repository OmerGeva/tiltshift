//! Surveyed tree positions come off a raster: whole metres in Boston, four feet
//! in the New York canopy model, slightly turned against the city grid. Find it.
#[cfg(feature = "enc")]
use std::f64::consts::TAU;
pub type Grid = [i32; 6]; // origin and two steps, 16 fractional bits

pub fn at(g: &Grid, u: i32, v: i32) -> (i32, i32) {
    let f = |o: i32, a: i32, b: i32| ((o as i64 + a as i64 * u as i64 + b as i64 * v as i64 + 32768) >> 16) as i32;
    (f(g[0], g[2], g[4]), f(g[1], g[3], g[5]))
}
#[cfg(feature = "enc")]
fn score(p: &[(i32, i32)], f: (f64, f64)) -> (f64, f64) {
    let (mut c, mut s) = (0., 0.);
    for &(x, y) in p { let a = TAU * (f.0 * x as f64 + f.1 * y as f64); c += a.cos(); s += a.sin(); }
    (c.hypot(s) / p.len() as f64, s.atan2(c) / TAU)
}
#[cfg(feature = "enc")]
/// Nearest lattice indices, exact inverse checks are left to the caller.
pub fn index(g: &Grid, p: (i32, i32)) -> Option<(i32, i32)> {
    let (x, y) = (p.0 as f64 * 65536. - g[0] as f64, p.1 as f64 * 65536. - g[1] as f64);
    let d = g[2] as f64 * g[5] as f64 - g[4] as f64 * g[3] as f64;
    let u = ((x * g[5] as f64 - y * g[4] as f64) / d).round() as i32;
    let v = ((y * g[2] as f64 - x * g[3] as f64) / d).round() as i32;
    (at(g, u, v) == p && u.abs() < 16000 && v.abs() < 16000).then_some((u, v))
}
#[cfg(feature = "enc")]
pub fn fit(p: &[(i32, i32)], q: f64) -> Option<Grid> {
    if p.is_empty() { return None; }
    let metre: Grid = [0, 0, (q * 65536.) as i32, 0, 0, (q * 65536.) as i32];
    if p.iter().filter(|&&p| index(&metre, p).is_some()).count() * 3 > p.len() { return Some(metre); }
    turned(p, q)
}
#[cfg(feature = "enc")]
pub fn turned(p: &[(i32, i32)], q: f64) -> Option<Grid> {
    if p.len() < 16 { return None; }
    let some: Vec<_> = p.iter().step_by((p.len() / 96).max(1)).copied().collect();
    let few: Vec<_> = some.iter().take(48).copied().collect();
    let mut best: Option<(usize, Grid)> = None;
    for step in [1.2192, 0.6096] {
        let mut axes = [(0f64, 0f64); 2];
        let mut ok = true;
        for axis in 0..2 {
            let mut top = (0., (0., 0.));
            let turns = if step == 1.0 { 0 } else { 60 };
            for r in -turns..=turns { for k in -5..=5i32 {
                let l = (1. + k as f64 * 0.0008) / (step * q);
                let t = r as f64 * 0.0008;
                let f = if axis == 0 { (l * t.cos(), l * t.sin()) } else { (-l * t.sin(), l * t.cos()) };
                let s = score(&few, f).0;
                if s > top.0 { top = (s, f); }
            } }
            // Climb to the peak on more points.
            let mut h = 0.0003 / (step * q);
            top.0 = score(&some, top.1).0;
            while h > 1e-9 {
                let mut moved = false;
                for (a, b) in [(h, 0.), (-h, 0.), (0., h), (0., -h)] {
                    let f = (top.1.0 + a, top.1.1 + b);
                    let s = score(&some, f).0;
                    if s > top.0 { top = (s, f); moved = true; }
                }
                if !moved { h *= 0.5; }
            }
            if top.0 < 0.3 { ok = false; break; }
            axes[axis] = top.1;
        }
        if !ok { continue; }
        let (f, g) = (axes[0], axes[1]);
        let (a, b) = (score(p, f).1, score(p, g).1);
        let d = f.0 * g.1 - f.1 * g.0;
        let mut m = [(g.1 / d), (-g.0 / d), (-f.1 / d), (f.0 / d)]; // d(x,y)/du, d(x,y)/dv
        let mut o = (a * m[0] + b * m[2], a * m[1] + b * m[3]);
        // Least squares on the points which are clearly on it.
        let mut grid = [0; 6];
        for _ in 0..4 {
            let mut n = [[0f64; 3]; 3];
            let mut r = [[0f64; 3]; 2];
            for &(x, y) in p {
                let (x, y) = (x as f64, y as f64);
                let e = (x - o.0, y - o.1);
                let d = m[0] * m[3] - m[1] * m[2];
                let u = ((e.0 * m[3] - e.1 * m[2]) / d).round();
                let v = ((e.1 * m[0] - e.0 * m[1]) / d).round();
                let w = (e.0 - u * m[0] - v * m[2], e.1 - u * m[1] - v * m[3]);
                if w.0.abs() > 1.1 || w.1.abs() > 1.1 { continue; }
                let k = [1., u, v];
                for i in 0..3 { for j in 0..3 { n[i][j] += k[i] * k[j]; } r[0][i] += k[i] * x; r[1][i] += k[i] * y; }
            }
            let det = |a: &[[f64; 3]; 3]| a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0]) + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]);
            let d = det(&n);
            if d.abs() < 1e-3 { break; }
            let solve = |r: &[f64; 3], k: usize| { let mut a = n; for i in 0..3 { a[i][k] = r[i]; } det(&a) / d };
            o = (solve(&r[0], 0), solve(&r[1], 0));
            m = [solve(&r[0], 1), solve(&r[1], 1), solve(&r[0], 2), solve(&r[1], 2)];
        }
        let fix = |v: f64| (v * 65536.).round() as i32;
        if m.iter().any(|v| !v.is_finite() || v.abs() > 1000.) { continue; }
        // Walk the origin into the tile's middle so indices stay small.
        grid.copy_from_slice(&[fix(o.0), fix(o.1), fix(m[0]), fix(m[1]), fix(m[2]), fix(m[3])]);
        let n = p.iter().filter(|&&p| index(&grid, p).is_some()).count();
        // Each point on the lattice saves about seven bits, and the table costs 24 bytes.
        let gain = n as f64 * (2. * (step * q).log2() - 0.5);
        if gain > 260. && best.as_ref().is_none_or(|b| n > b.0) { best = Some((n, grid)); }
    }
    best.map(|b| b.1)
}

