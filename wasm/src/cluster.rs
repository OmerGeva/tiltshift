//! Port of cluster() and narrow() in clusters.ts, in one go: group triangles
//! by an 8x8 grid of the tile, record the extent of each group, drop unused
//! vertices and write the final indices once.
use crate::arena::Arena;
use core::arch::wasm32::*;

const RECORD: usize = 8;
const SIDE: i32 = 8;
const BINS: usize = (SIDE * SIDE) as usize + 1;
/// Cell coordinate to Morton bits.
const SPREAD: v128 = u8x16(0, 1, 4, 5, 16, 17, 20, 21, 0, 0, 0, 0, 0, 0, 0, 0);

type Quad = [u32; 4];

#[derive(Clone, Copy)]
struct Bin {
    lo: v128, // x y z, then a lane of noise
    hi: v128,
    tris: u32,
}

#[inline(always)]
fn load(q: &Quad) -> v128 {
    u32x4(q[0], q[1], q[2], q[3])
}

pub struct Packed<'a> {
    pub verts: &'a [Quad],
    pub narrow: bool,
    /// u16 or u32 values, by `narrow`.
    pub indices: *const u8,
    pub count: u32,
    pub clusters: &'a [[u32; RECORD]],
}

/// Assign triangles to bins, or `None` if one bin takes them all. Marks the
/// vertices they use.
fn bin<'a>(
    arena: &'a Arena, verts: &[Quad], wide: usize, tris: &[[u32; 3]], origin: [f64; 2], size: f64, used: &mut [u32],
) -> Option<(&'a [u8], &'a [[u32; RECORD]], [u32; BINS])> {
    let scale = SIDE as f64 / size;
    let limit = f64x2_splat(1.45 / scale);
    let origin = f64x2(origin[0], origin[1]);
    let (half, scale) = (f64x2_splat(0.5), f64x2_splat(scale));
    let (first, last) = (i32x4_splat(0), i32x4_splat(SIDE - 1));
    let groups = arena.slice::<u8>(tris.len());
    let empty = Bin { lo: f32x4_splat(f32::INFINITY), hi: f32x4_splat(f32::NEG_INFINITY), tris: 0 };
    let mut bins = [empty; BINS];
    for (t, group) in tris.iter().zip(groups.iter_mut()) {
        for i in t { used[*i as usize] = 1; }
        let [a, b, c] = t.map(|i| load(&verts[i as usize * wide]));
        let lo = f32x4_min(f32x4_min(a, b), c);
        let hi = f32x4_max(f32x4_max(a, b), c);
        let (l, h) = (f64x2_promote_low_f32x4(lo), f64x2_promote_low_f32x4(hi));
        let bin = if v128_any_true(f64x2_gt(f64x2_sub(h, l), limit)) {
            // Keep long triangles separate so one river cannot enlarge a block.
            0
        } else {
            let cell = f64x2_mul(f64x2_sub(f64x2_mul(f64x2_add(l, h), half), origin), scale);
            // Truncation differs from floor only below zero, which clamps to zero.
            let cell = i32x4_min(i32x4_max(i32x4_trunc_sat_f64x2_zero(cell), first), last);
            // x in the low half and y in the high half, then y << 1 folded onto x.
            let bits = u64x2_extract_lane::<0>(u8x16_swizzle(SPREAD, cell));
            1 + (bits | bits >> 31) as u8
        };
        *group = bin;
        let r = &mut bins[bin as usize];
        r.lo = f32x4_min(r.lo, lo);
        r.hi = f32x4_max(r.hi, hi);
        r.tris += 1;
    }
    let used = bins.iter().filter(|b| b.tris != 0).count();
    if used <= 1 { return None; }
    let records = arena.slice::<[u32; RECORD]>(used);
    let mut offset = [0; BINS];
    let mut cursor = 0;
    let occupied = bins.iter().enumerate().filter(|(_, b)| b.tris != 0);
    for (record, (i, b)) in records.iter_mut().zip(occupied) {
        *record = [
            ((cursor * 3) as f32).to_bits(),
            ((b.tris * 3) as f32).to_bits(),
            u32x4_extract_lane::<0>(b.lo),
            u32x4_extract_lane::<1>(b.lo),
            u32x4_extract_lane::<2>(b.lo),
            u32x4_extract_lane::<0>(b.hi),
            u32x4_extract_lane::<1>(b.hi),
            u32x4_extract_lane::<2>(b.hi),
        ];
        offset[i] = cursor;
        cursor += b.tris;
    }
    Some((groups, records, offset))
}

/// `area` is the west and south edge and the size of a tile, where clusters
/// are wanted. A vertex takes `wide` quads, its position first.
pub fn finish<'a>(
    arena: &'a Arena, verts: &'a mut [Quad], wide: usize, tris: &[[u32; 3]], area: Option<([f64; 2], f64)>,
    spans: &mut [[f32; 6]],
) -> Packed<'a> {
    let count = verts.len() / wide;
    let used = arena.slice::<u32>(count);
    used.fill(0);
    let bins = match area {
        Some((origin, size)) if tris.len() >= 2048 => bin(arena, verts, wide, tris, origin, size, used),
        _ => {
            if count >= 4096 {
                for i in tris.as_flattened() { used[*i as usize] = 1; }
            }
            None
        }
    };
    let mut kept = count;
    let mut remap: &[u32] = &[];
    if count >= 4096 {
        let n = used.iter().sum::<u32>() as usize;
        if (n as f64) < count as f64 * 0.97 || (n <= 65535 && count > 65535) {
            let mut to = 0;
            for (i, slot) in used.iter_mut().enumerate() {
                let keep = *slot != 0;
                *slot = to as u32;
                if !keep { continue; }
                for k in 0..wide { verts[to * wide + k] = verts[i * wide + k]; }
                to += 1;
            }
            // Even discarded endpoints move to the next live vertex.
            for span in spans {
                for i in &mut span[4..] { *i = used.get(*i as usize).copied().unwrap_or(n as u32) as f32; }
            }
            kept = n;
            remap = used;
        }
    }
    // WebGL 2 reserves index 65535 for primitive restart.
    let narrow = kept <= 65535;
    let indices = if narrow {
        let out = arena.slice::<[u16; 3]>(tris.len());
        scatter(tris, remap, &bins, out, |i| i as u16);
        out.as_ptr().cast()
    } else {
        let out = arena.slice::<[u32; 3]>(tris.len());
        scatter(tris, remap, &bins, out, |i| i);
        out.as_ptr().cast()
    };
    Packed { verts: &verts[..kept * wide], narrow, indices, count: tris.len() as u32 * 3, clusters: bins.map_or(&[], |b| b.1) }
}

#[inline(always)]
fn scatter<T>(
    tris: &[[u32; 3]], remap: &[u32], bins: &Option<(&[u8], &[[u32; RECORD]], [u32; BINS])>,
    out: &mut [[T; 3]], cast: impl Fn(u32) -> T,
) {
    let corner = |i: u32| cast(if remap.is_empty() { i } else { remap[i as usize] });
    match bins {
        None => {
            for (t, slot) in tris.iter().zip(out) { *slot = t.map(corner); }
        }
        Some((groups, _, offset)) => {
            let mut offset = *offset;
            for (t, group) in tris.iter().zip(groups.iter()) {
                let k = &mut offset[*group as usize];
                out[*k as usize] = t.map(corner);
                *k += 1;
            }
        }
    }
}
