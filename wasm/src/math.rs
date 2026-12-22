//! The parts of JavaScript's Math which decide bits of a mesh.
use core::arch::wasm32::*;

#[inline(always)]
pub fn sqrt(v: f64) -> f64 {
    f64x2_extract_lane::<0>(f64x2_sqrt(f64x2_splat(v)))
}
#[inline(always)]
pub fn floor(v: f64) -> f64 {
    f64x2_extract_lane::<0>(f64x2_floor(f64x2_splat(v)))
}
#[inline(always)]
pub fn ceil(v: f64) -> f64 {
    f64x2_extract_lane::<0>(f64x2_ceil(f64x2_splat(v)))
}
/// Math.round: halves go up, also below zero.
#[inline(always)]
pub fn round(v: f64) -> f64 {
    let c = ceil(v);
    if c - 0.5 > v { c - 1.0 } else { c }
}
/// Math.min and Math.max without NaN. Neither zero is negative here.
#[inline(always)]
pub fn min(a: f64, b: f64) -> f64 {
    if b < a { b } else { a }
}
#[inline(always)]
pub fn max(a: f64, b: f64) -> f64 {
    if b > a { b } else { a }
}

/// Math.hypot as V8 computes it, with scaling and a compensated sum. Other
/// engines round the last bit differently. With this a mesh is the same in all.
#[inline(always)]
pub fn hypot<const N: usize>(v: [f64; N]) -> f64 {
    let v = v.map(f64::abs);
    let top = v.iter().fold(0.0, |a, b| max(a, *b));
    if top == 0.0 { return 0.0; }
    let (mut sum, mut lost) = (0.0, 0.0);
    for v in v {
        let n = v / top;
        let part = n * n - lost;
        let next = sum + part;
        lost = (next - sum) - part;
        sum = next;
    }
    sqrt(sum) * top
}
/// The usual `Math.hypot(...)||1` of a divisor.
#[inline(always)]
pub fn length<const N: usize>(v: [f64; N]) -> f64 {
    let d = hypot(v);
    if d == 0.0 { 1.0 } else { d }
}
