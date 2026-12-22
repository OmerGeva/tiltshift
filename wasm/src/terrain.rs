//! Port of terrain.ts. The grid is uploaded once and outlives the tiles.
use crate::arena::Arena;
use crate::math::floor;
use core::arch::wasm32::*;

/// Finer offsets inside some of the coarse cells.
#[derive(Clone, Copy)]
struct Detail {
    scale: usize,
    /// One past the index of a cell's patch, or zero.
    cells: &'static [u16],
    patches: &'static [i16],
}
#[derive(Clone, Copy)]
pub struct Relief {
    x: f64,
    y: f64,
    pub step: f64,
    /// 1 / step, if that is exact.
    inverse: Option<f64>,
    width: usize,
    height: usize,
    values: &'static [i16],
    detail: Option<Detail>,
}

/// Height in one cell. The diagonal runs NW-SE. Either side is as likely, so
/// pick the corners and weights without a branch.
#[inline(always)]
fn plane(a: &[i16], k: usize, w: usize, dx: f64, dy: f64) -> f64 {
    let low = dx + dy <= 1.0;
    let at = |i: usize, j: usize| a[if low { i } else { j }] as f64;
    let weight = |i: f64, j: f64| if low { i } else { j };
    weight(1.0 - dx - dy, dx + dy - 1.0) * at(k, k + w + 1)
        + weight(dx, 1.0 - dx) * at(k + 1, k + w)
        + weight(dy, 1.0 - dy) * at(k + w, k + 1)
}
/// The reciprocal of a power of two divides exactly.
fn inverse(step: f64) -> Option<f64> {
    let exact = step.to_bits() & ((1 << 52) - 1) == 0;
    exact.then_some(1.0 / step)
}

impl Relief {
    /// `head` is x, y, step, width, height and scale, or zero without detail.
    pub fn new(head: [f64; 6], values: &'static [i16], cells: &'static [u16], patches: &'static [i16]) -> Self {
        let [x, y, step, width, height, scale] = head;
        let detail = (scale > 0.0).then_some(Detail { scale: scale as usize, cells, patches });
        Self { x, y, step, inverse: inverse(step), width: width as usize, height: height as usize, values, detail }
    }
    pub fn plain(self) -> Self {
        Self { detail: None, ..self }
    }
    pub fn has_detail(&self) -> bool {
        self.detail.is_some()
    }
    /// overview() in terrain.ts: every 256 m, where the grid divides evenly.
    pub fn overview(self, arena: &'static Arena) -> Self {
        let m = 256.0 / self.step;
        let (w, h) = ((self.width - 1) as f64 / m + 1.0, (self.height - 1) as f64 / m + 1.0);
        if self.step >= 256.0 || [m, w, h].iter().any(|v| floor(*v) != *v) {
            return self;
        }
        let (m, width, height) = (m as usize, w as usize, h as usize);
        let values = arena.slice::<i16>(width * height);
        for (i, v) in values.iter_mut().enumerate() {
            *v = self.values[m * (i / width * self.width + i % width)];
        }
        Self { width, height, step: 256.0, inverse: inverse(256.0), values, detail: None, ..self }
    }

    /// Spacing of the triangles in the coarse cell at a point.
    pub fn cell_step(&self, x: f64, y: f64) -> f64 {
        let Some(d) = &self.detail else { return self.step };
        let (i, j) = (floor((x - self.x) / self.step), floor((y - self.y) / self.step));
        let key = j * self.width as f64 + i;
        let refined = key >= 0.0 && d.cells.get(key as usize).is_some_and(|c| *c != 0);
        if refined { self.step / d.scale as f64 } else { self.step }
    }

    /// Divide by the spacing.
    #[inline(always)]
    pub fn cells(&self, v: v128) -> v128 {
        match self.inverse {
            Some(k) => f64x2_mul(v, f64x2_splat(k)),
            None => f64x2_div(v, f64x2_splat(self.step)),
        }
    }
    #[inline(always)]
    pub fn height(&self, x: f64, y: f64) -> f64 {
        let last = f64x2((self.width - 1) as f64, (self.height - 1) as f64);
        let uv = self.cells(f64x2_sub(f64x2(x, y), f64x2(self.x, self.y)));
        let uv = f64x2_pmax(f64x2_pmin(uv, last), f64x2_splat(0.0));
        let ij = i32x4_min(i32x4_trunc_sat_f64x2_zero(uv), i32x4(self.width as i32 - 2, self.height as i32 - 2, 0, 0));
        let d = f64x2_sub(uv, f64x2_convert_low_i32x4(ij));
        let (dx, dy) = (f64x2_extract_lane::<0>(d), f64x2_extract_lane::<1>(d));
        let k = i32x4_extract_lane::<1>(ij) as usize * self.width + i32x4_extract_lane::<0>(ij) as usize;
        let height = 0.25 * plane(self.values, k, self.width, dx, dy);
        match &self.detail {
            Some(d) if d.cells[k] != 0 => height + d.offset(d.cells[k] as usize - 1, dx, dy),
            _ => height,
        }
    }
}
impl Detail {
    #[inline(never)]
    fn offset(&self, cell: usize, dx: f64, dy: f64) -> f64 {
        let (n, side) = (self.scale, self.scale + 1);
        let (fx, fy) = (dx * n as f64, dy * n as f64);
        let (ix, iy) = ((fx as usize).min(n - 1), (fy as usize).min(n - 1));
        let patch = &self.patches[cell * side * side..][..side * side];
        (0.25 / n as f64) * plane(patch, iy * side + ix, side, fx - ix as f64, fy - iy as f64)
    }
}
