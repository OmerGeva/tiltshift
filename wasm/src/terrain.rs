//! Port of terrain.ts. The grid is uploaded once and outlives the tiles.
use crate::arena::Arena;
use crate::math::{floor, max, min};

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
    width: usize,
    height: usize,
    values: &'static [i16],
    detail: Option<Detail>,
}

/// Height in one cell. The diagonal runs NW-SE.
#[inline(always)]
fn plane(a: &[i16], k: usize, w: usize, dx: f64, dy: f64) -> f64 {
    let at = |i: usize| a[i] as f64;
    if dx + dy <= 1.0 {
        (1.0 - dx - dy) * at(k) + dx * at(k + 1) + dy * at(k + w)
    } else {
        (dx + dy - 1.0) * at(k + w + 1) + (1.0 - dx) * at(k + w) + (1.0 - dy) * at(k + 1)
    }
}

impl Relief {
    /// `head` is x, y, step, width, height and scale, or zero without detail.
    pub fn new(head: [f64; 6], values: &'static [i16], cells: &'static [u16], patches: &'static [i16]) -> Self {
        let [x, y, step, width, height, scale] = head;
        let detail = (scale > 0.0).then_some(Detail { scale: scale as usize, cells, patches });
        Self { x, y, step, width: width as usize, height: height as usize, values, detail }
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
        Self { width, height, step: 256.0, values, detail: None, ..self }
    }

    /// Spacing of the triangles in the coarse cell at a point.
    pub fn cell_step(&self, x: f64, y: f64) -> f64 {
        let Some(d) = &self.detail else { return self.step };
        let (i, j) = (floor((x - self.x) / self.step), floor((y - self.y) / self.step));
        let key = j * self.width as f64 + i;
        let refined = key >= 0.0 && d.cells.get(key as usize).is_some_and(|c| *c != 0);
        if refined { self.step / d.scale as f64 } else { self.step }
    }

    pub fn height(&self, x: f64, y: f64) -> f64 {
        let u = max(0.0, min((self.width - 1) as f64, (x - self.x) / self.step));
        let v = max(0.0, min((self.height - 1) as f64, (y - self.y) / self.step));
        let (i, j) = ((u as usize).min(self.width - 2), (v as usize).min(self.height - 2));
        let (dx, dy, k) = (u - i as f64, v - j as f64, j * self.width + i);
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
