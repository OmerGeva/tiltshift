//! Port of fixtures.ts: a few sides for every mapped rooftop unit.
use crate::Trig;
use crate::math::max;
use crate::mesh::{Mesh, Point, UP, dims, norm, pack};

const SPRUCE: u32 = pack(64, 154, 114, 82);
const WOOD: u32 = pack(64, 190, 146, 104);
const HOOP: u32 = pack(64, 88, 91, 95);
const ZINC: u32 = pack(64, 145, 156, 165);
const PANEL: u32 = pack(64, 203, 201, 192);
const EDGE: u32 = pack(64, 177, 181, 181);

pub struct Unit {
    pub x: f64,
    pub y: f64,
    pub z: f64,
    pub w: f64,
    pub d: f64,
    pub h: f64,
    /// Cosine and sine.
    pub turn: Point,
}

/// Four walls around a loop of corners.
fn walls(m: &mut Mesh, v: [Point; 4], bottom: f64, top: f64, material: impl Fn(usize) -> u32) {
    for i in 0..4 {
        let ([a, b], [e, f]) = (v[i], v[(i + 1) % 4]);
        let (n, mat) = (norm(f - b, a - e, 0.0), material(i));
        let j = m.plain(a, b, bottom, n, mat);
        m.plain(e, f, bottom, n, mat);
        m.plain(e, f, top, n, mat);
        m.plain(a, b, top, n, mat);
        m.quad(j);
    }
}

pub fn fixture(m: &mut Mesh, trig: &Trig, kind: u8, unit: Unit) {
    let Unit { x, y, z, w, d, h, turn: [c, s] } = unit;
    if kind == 0 {
        let signs = [[-1.0, -1.0], [1.0, -1.0], [1.0, 1.0], [-1.0, 1.0]];
        let pts = signs.map(|[i, j]: Point| {
            [x + (c * w * i - s * d * j) * 0.5, y + (s * w * i + c * d * j) * 0.5]
        });
        let top = m.count();
        for ([i, j], [a, b]) in signs.into_iter().zip(pts) {
            m.vertex(a, b, z + h, UP, 79, (i + 1.0) * 0.5, (j + 1.0) * 0.5, dims(w, d));
        }
        m.quad(top);
        walls(m, pts, z - 0.13, z + h, |i| if i % 2 == 1 { EDGE } else { PANEL });
        return;
    }
    let r = w * 0.5;
    let lip = z + h - 0.27;
    let start = z + max(0.12, h - w * 1.17);
    let band = |m: &mut Mesh, a: f64, b: f64, base: f64, cap: f64, mat: u32, staves: bool| {
        for i in 0..14 {
            let [tc, ts] = trig.side[i];
            let n = norm(tc * (b - a), ts * (b - a), base - cap);
            let tint = if staves && i % 4 == 1 { WOOD } else { mat };
            let ([pc, ps], [qc, qs]) = (trig.corner[i], trig.corner[i + 1]);
            let j = m.plain(x + pc * base, y + ps * base, a, n, tint);
            m.plain(x + qc * base, y + qs * base, a, n, tint);
            m.plain(x + qc * cap, y + qs * cap, b, n, tint);
            m.plain(x + pc * cap, y + ps * cap, b, n, tint);
            m.quad(j);
        }
    };
    let column = |m: &mut Mesh, a: f64, b: f64, w: f64, d: f64, bottom: f64, top: f64| {
        walls(m, [[a - w, b - d], [a + w, b - d], [a + w, b + d], [a - w, b + d]], bottom, top, |_| HOOP);
    };
    if kind == 1 && start - z > 0.5 {
        for dx in [-1.0, 1.0] {
            for dy in [-1.0, 1.0] {
                column(m, x + r * dx * 0.51, y + r * dy * 0.51, 0.092, 0.092, z - 0.32, start);
            }
        }
        band(m, start - 0.25, start, r * 0.95, r * 0.94, HOOP, false);
        let base = start - 0.22;
        for i in 0..14 {
            let [a, b] = [trig.slice[i], trig.slice[i + 1]].map(|[c, s]| [x + c * r * 0.94, y + s * r * 0.94, base]);
            m.face([x, y, base], a, b, HOOP);
        }
    } else {
        band(m, z - 0.1, start, r * 0.76, r * 0.69, HOOP, false);
    }
    band(m, start - 0.12, lip, r, r, SPRUCE, true);
    for f in [0.0, 0.21, 0.46, 0.79, 0.98] {
        let a = start + f * (lip - start);
        band(m, a - 0.066, a + 0.066, r + 0.038, r + 0.038, HOOP, false);
    }
    band(m, lip - 0.07, lip + 0.015, r + 0.15, r + 0.15, HOOP, false);
    band(m, lip, z + h + 0.56, r + 0.15, 0.0, ZINC, false);
    band(m, z + h + 0.51, z + h + 0.72, r * 0.125, r * 0.094, HOOP, false);
    band(m, z + h + 0.72, z + h + 0.78, r * 0.137, 0.0, ZINC, false);
    for dx in [-0.29, 0.29] {
        column(m, x + dx, y - r - 0.18, 0.033, 0.032, z - 0.065, lip + 0.28);
    }
    let mut f = z + 0.28;
    while f < lip {
        column(m, x, y - r - 0.18, 0.29, 0.035, f, f + 0.043);
        f += 0.42;
    }
}
