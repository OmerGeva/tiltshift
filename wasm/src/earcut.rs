//! Port of earcut 3.2.5, 2D only, from https://github.com/mapbox/earcut.
//!
//! Ring nodes live in a scope of the arena and link to each other through
//! `Cell`s, so list surgery needs neither bounds checks nor reference counts.
//! Function names and evaluation order follow the original.
//!
//! Rings of up to 64 points on a grid, which is almost all of them, are cut in
//! `Small` instead. Whole numbers of 16 bits test four points at once there.
use crate::arena::{List, Scratch};
use core::arch::wasm32::*;
use core::cell::Cell;
use core::cmp::Ordering;
use core::marker::PhantomData;
use core::ptr::{self, NonNull};

type Ref<'a> = &'a Node<'a>;

/// Address of a node in the same scope. Nodes form cycles, so a link has to
/// exist before its target. Only this module creates links, always to a slot
/// that `Scratch::place` fills before anyone can follow it.
struct Link<'a>(NonNull<Node<'a>>, PhantomData<Ref<'a>>);
impl Copy for Link<'_> {}
impl Clone for Link<'_> {
    fn clone(&self) -> Self {
        *self
    }
}
impl<'a> From<Ref<'a>> for Link<'a> {
    #[inline(always)]
    fn from(node: Ref<'a>) -> Self {
        Self(NonNull::from(node), PhantomData)
    }
}

struct Node<'a> {
    x: f64,
    y: f64,
    prev: Cell<Link<'a>>,
    next: Cell<Link<'a>>,
    prev_z: Cell<Option<Ref<'a>>>,
    next_z: Cell<Option<Ref<'a>>>,
    /// Morton code while clipping, owning block while merging holes.
    z: Cell<i32>,
    i: u32,
    /// A one-point hole, which filtering must keep.
    steiner: Cell<bool>,
}

impl<'a> Node<'a> {
    #[inline(always)]
    fn new(i: u32, x: f64, y: f64, prev: Link<'a>, next: Link<'a>) -> Self {
        Self {
            x,
            y,
            prev: Cell::new(prev),
            next: Cell::new(next),
            prev_z: Cell::new(None),
            next_z: Cell::new(None),
            z: Cell::new(0),
            i,
            steiner: Cell::new(false),
        }
    }
    #[inline(always)]
    fn prev(&self) -> Ref<'a> {
        // SAFETY: links lead to initialized nodes, which live for 'a and only change in Cells.
        unsafe { self.prev.get().0.as_ref() }
    }
    #[inline(always)]
    fn next(&self) -> Ref<'a> {
        // SAFETY: as in prev.
        unsafe { self.next.get().0.as_ref() }
    }
    #[inline(always)]
    fn xy(&self) -> v128 {
        f64x2(self.x, self.y)
    }
    #[inline(always)]
    fn is(&self, other: &Self) -> bool {
        ptr::eq(self, other)
    }
}

/// Edges per block of the hole-bridge index.
const K: usize = 16;

/// Bounds of a run of ring edges, so the leftward ray can skip the whole run.
#[derive(Clone, Copy)]
struct Block<'a> {
    min_x: f64,
    min_y: f64,
    max_x: f64,
    max_y: f64,
    head: Ref<'a>,
    stop: Ref<'a>,
}

impl Block<'_> {
    #[inline(always)]
    fn cover(&mut self, p: &Node) {
        if p.x < self.min_x { self.min_x = p.x; }
        if p.x > self.max_x { self.max_x = p.x; }
        if p.y < self.min_y { self.min_y = p.y; }
        if p.y > self.max_y { self.max_y = p.y; }
    }
    /// Removed nodes keep their links, so step past them to the live run.
    fn heal(&mut self) {
        while !self.stop.prev().next().is(self.stop) { self.stop = self.stop.next(); }
        while !self.head.prev().next().is(self.head) { self.head = self.head.next(); }
    }
}

/// Half of a split polygon waiting for its turn.
struct Pending<'a> {
    ring: Ref<'a>,
    below: Option<&'a Pending<'a>>,
}

type Keyed<'a> = (u32, Ref<'a>);

/// A ring of up to 64 corners in clockwise order. Coordinates count from its first point, in
/// steps of the grid, so differences and their cross products are exact in 16 and 32 bits.
struct Small<'a> {
    /// y in the high half and x in the low.
    at: &'a mut [u32],
    ids: &'a mut [u32],
    prev: &'a mut [u8],
    next: &'a mut [u8],
    n: usize,
    origin: v128,
    grid: v128,
    /// Set if a point is too far from the first one.
    far: bool,
}
impl<'a> Small<'a> {
    const MAX: usize = 64;
    #[inline(always)]
    fn new(arena: Scratch<'a>, [x, y]: [f64; 2], grid: f64) -> Self {
        Self {
            at: arena.slice(Self::MAX),
            ids: arena.slice(Self::MAX),
            prev: arena.slice(Self::MAX),
            next: arena.slice(Self::MAX),
            n: 0,
            origin: f64x2(x, y),
            grid: f64x2_splat(grid),
            far: false,
        }
    }
    #[inline(always)]
    fn push(&mut self, i: u32, [x, y]: [f64; 2]) {
        let v = i32x4_trunc_sat_f64x2_zero(f64x2_mul(f64x2_sub(f64x2(x, y), self.origin), self.grid));
        let (x, y) = (i32x4_extract_lane::<0>(v), i32x4_extract_lane::<1>(v));
        // Two such points are less than 1 << 15 apart.
        self.far |= (x + 0x3fff) as u32 | (y + 0x3fff) as u32 > 0x7fff;
        self.at[self.n] = x as u32 & 0xffff | (y as u32) << 16;
        self.ids[self.n] = i;
        self.n += 1;
    }
    /// The same sign as `area`.
    #[inline(always)]
    fn convex(&self, p: usize, q: usize, r: usize) -> bool {
        let [[px, py], [qx, qy], [rx, ry]] = [p, q, r].map(|i| split(self.at[i]));
        (qy - py) * (rx - qx) < (qx - px) * (ry - qy)
    }
    /// Cut off ears until none are left, or until a lap finds no more. Returns where it stopped.
    #[inline(always)]
    fn clip(&mut self, mut ear: usize, triangles: &mut [[u32; 3]], count: &mut usize) -> Option<usize> {
        let n = self.n;
        // Only corners which are not convex can block an ear.
        let mut reflex = 0u64;
        for k in 0..n {
            let (i, j) = (if k == 0 { n - 1 } else { k - 1 }, if k + 1 == n { 0 } else { k + 1 });
            (self.prev[k], self.next[k]) = (i as u8, j as u8);
            reflex |= (!self.convex(i, k, j) as u64) << k;
        }
        let mut stop = ear;
        loop {
            let (i, k) = (self.prev[ear] as usize, self.next[ear] as usize);
            if i == k { return None; }
            if reflex >> ear & 1 == 0 && !self.blocked(i, ear, k, reflex & !(1 << i | 1 << k)) {
                triangles[*count] = [self.ids[i], self.ids[ear], self.ids[k]];
                *count += 1;
                (self.next[i], self.prev[k]) = (k as u8, i as u8);
                let (h, l) = (self.prev[i] as usize, self.next[k] as usize);
                reflex = reflex & !(1 << i | 1 << k)
                    | (!self.convex(h, i, k) as u64) << i
                    | (!self.convex(i, k, l) as u64) << k;
                (ear, stop) = (k, k);
                continue;
            }
            ear = k;
            if ear == stop { return Some(ear); }
        }
    }
    /// Whether one of the `others` lies in the triangle, its edges included. A corner in the
    /// same place as the first doesn't count.
    #[inline(always)]
    fn blocked(&self, i: usize, ear: usize, k: usize, others: u64) -> bool {
        if others == 0 { return false; }
        let [a, b, c] = [i, ear, k].map(|i| self.at[i]);
        // (y, -x) of an edge from p to q.
        let normal = |p: u32, q: u32| {
            let ([px, py], [qx, qy]) = (split(p), split(q));
            u32x4_splat((qy - py) as u32 & 0xffff | ((px - qx) as u32) << 16)
        };
        let (ca, ab, bc) = (normal(a, c), normal(b, a), normal(c, b));
        let (a, b) = (u32x4_splat(a), u32x4_splat(b));
        let mut hit = u32x4_splat(0);
        for (g, p) in self.at[..self.n.next_multiple_of(4)].as_chunks::<4>().0.iter().enumerate() {
            let p = u32x4(p[0], p[1], p[2], p[3]);
            let (u, v) = (i16x8_sub(p, a), i16x8_sub(p, b));
            // The sign bit is clear on the inner side of an edge.
            let out = v128_or(v128_or(i32x4_dot_i16x8(u, ca), i32x4_dot_i16x8(u, ab)), i32x4_dot_i16x8(v, bc));
            let among = v128_and(u32x4_splat((others >> (4 * g)) as u32), u32x4(1, 2, 4, 8));
            let inside = v128_and(i32x4_gt(out, i32x4_splat(-1)), i32x4_ne(p, a));
            hit = v128_or(hit, v128_and(inside, among));
        }
        v128_any_true(hit)
    }
}
#[inline(always)]
fn split(p: u32) -> [i32; 2] {
    [p as i16 as i32, p as i32 >> 16]
}

struct Earcut<'a> {
    arena: Scratch<'a>,
    triangles: &'a mut [[u32; 3]],
    count: usize,
    pending: Option<&'a Pending<'a>>,
    /// Present only while holes merge, so removals keep its boxes covering their edges.
    blocks: Option<List<'a, Block<'a>>>,
    /// Scratch for z-order sorting.
    keys: Option<[List<'a, Keyed<'a>>; 2]>,
    max_nodes: usize,
    filtered_out: bool,
}

/// `holes` are the first points of rings after the outer one, which must be
/// ascending. Every ring has a point. All coordinates are multiples of `1 / grid` from each
/// other, unless it's zero. `None` where the order of the holes, and so the
/// result, depends on the sort of the JS engine.
pub fn earcut<'a>(arena: Scratch<'a>, points: &[[f64; 2]], holes: &[u32], grid: f64) -> Option<&'a [[u32; 3]]> {
    let n = points.len();
    let outer = &points[..holes.first().map_or(n, |h| *h as usize)];
    // Every bridge adds two nodes. A ring of m nodes gives at most m - 2 triangles and a split
    // into two rings adds two nodes, so no later step can exceed this bound.
    let max_nodes = n + 2 * holes.len();
    let mut e = Earcut {
        arena,
        triangles: arena.slice(max_nodes),
        count: 0,
        pending: None,
        blocks: None,
        keys: None,
        max_nodes,
        filtered_out: false,
    };
    if holes.is_empty() && e.cut_points(outer, grid) { return Some(&e.triangles[..e.count]); }
    let ring = e.linked_list(outer, 0, true);
    if !ring.next().is(ring.prev()) {
        let ring = if holes.is_empty() { ring } else { e.eliminate_holes(points, holes, ring)? };
        // Past 80 points a hole outside of the outer ring confuses the original's hashes.
        if !holes.is_empty() && n <= 80 && e.cut_list(ring, grid) { return Some(&e.triangles[..e.count]); }
        // Hash by z-order only when the shape is not too simple.
        let grid = if n > 80 { Grid::new(outer) } else { None };
        match grid {
            Some(grid) => e.clip_all(ring, &grid),
            None => e.clip_all(ring, &NoGrid),
        }
    }
    Some(&e.triangles[..e.count])
}

/// JS `v | 0`.
#[inline(always)]
fn to_int32(v: f64) -> i32 {
    if v > -2147483649.0 && v < 2147483648.0 { v as i32 } else { wrap_int32(v) }
}
#[cold]
fn wrap_int32(v: f64) -> i32 {
    let bits = v.to_bits();
    let shift = (bits >> 52 & 0x7ff) as i32 - 1075;
    let mantissa = bits & ((1 << 52) - 1) | 1 << 52;
    let low = match shift {
        -63..0 => (mantissa >> -shift) as u32,
        0..32 => (mantissa << shift) as u32,
        _ => 0, // also NaN and the infinities
    };
    if v < 0.0 { low.wrapping_neg() as i32 } else { low as i32 }
}

/// How `earcut_linked` searches for points inside a candidate ear.
trait Search<'a>: Copy {
    const HASHED: bool;
    fn is_ear(self, ear: Ref<'a>) -> bool;
    fn z(self, x: f64, y: f64) -> i32;
}

struct Grid {
    min_x: f64,
    min_y: f64,
    inv_size: f64,
}
struct NoGrid;

impl Grid {
    fn new(outer: &[[f64; 2]]) -> Option<Self> {
        let [mut min_x, mut min_y] = *outer.first()?;
        let (mut max_x, mut max_y) = (min_x, min_y);
        for &[x, y] in outer {
            if x < min_x { min_x = x; }
            if y < min_y { min_y = y; }
            if x > max_x { max_x = x; }
            if y > max_y { max_y = y; }
        }
        let size = max(max_x - min_x, max_y - min_y);
        // Zero and NaN both mean no hashing.
        (size.abs() > 0.0 && 32767.0 / size != 0.0)
            .then(|| Self { min_x, min_y, inv_size: 32767.0 / size })
    }
}

#[inline(always)]
fn interleave(v: i32) -> u32 {
    let mut v = v as u32;
    v = (v | v << 8) & 0x00FF00FF;
    v = (v | v << 4) & 0x0F0F0F0F;
    v = (v | v << 2) & 0x33333333;
    (v | v << 1) & 0x55555555
}

impl<'a> Search<'a> for &Grid {
    const HASHED: bool = true;
    #[inline(always)]
    fn z(self, x: f64, y: f64) -> i32 {
        let x = interleave(to_int32((x - self.min_x) * self.inv_size));
        let y = interleave(to_int32((y - self.min_y) * self.inv_size));
        (x | y << 1) as i32
    }
    #[inline(always)]
    fn is_ear(self, ear: Ref<'a>) -> bool {
        let t = Triangle::new(ear);
        let corner = |v| self.z(f64x2_extract_lane::<0>(v), f64x2_extract_lane::<1>(v));
        let (min_z, max_z) = (corner(t.lo), corner(t.hi));
        let mut p = ear.prev_z.get();
        while let Some(n) = p && n.z.get() >= min_z {
            if !n.is(t.c) && t.blocked_by(n) { return false; }
            p = n.prev_z.get();
        }
        let mut p = ear.next_z.get();
        while let Some(n) = p && n.z.get() <= max_z {
            if !n.is(t.c) && t.blocked_by(n) { return false; }
            p = n.next_z.get();
        }
        true
    }
}

impl<'a> Search<'a> for &NoGrid {
    const HASHED: bool = false;
    fn z(self, _: f64, _: f64) -> i32 {
        0
    }
    #[inline(always)]
    fn is_ear(self, ear: Ref<'a>) -> bool {
        let t = Triangle::new(ear);
        let mut p = t.c.next();
        while !p.is(t.a) {
            if t.blocked_by(p) { return false; }
            p = p.next();
        }
        true
    }
}

struct Triangle<'a> {
    a: Ref<'a>,
    b: Ref<'a>,
    c: Ref<'a>,
    lo: v128,
    hi: v128,
}
impl<'a> Triangle<'a> {
    #[inline(always)]
    fn new(b: Ref<'a>) -> Self {
        let (a, c) = (b.prev(), b.next());
        let (p, q, r) = (a.xy(), b.xy(), c.xy());
        Self {
            a, b, c,
            lo: f64x2_min(f64x2_min(p, q), r),
            hi: f64x2_max(f64x2_max(p, q), r),
        }
    }
    #[inline(always)]
    fn blocked_by(&self, p: Ref<'a>) -> bool {
        let (a, b, c) = (self.a, self.b, self.c);
        // Four unpredictable branches in one. That took a quarter off earcut's runtime.
        !outside(p.xy(), self.lo, self.hi)
            && !equals(a, p)
            && point_in_triangle(a.x, a.y, b.x, b.y, c.x, c.y, p.x, p.y)
            && area(p.prev(), p, p.next()) >= 0.0
    }
}

#[inline(always)]
fn outside(p: v128, lo: v128, hi: v128) -> bool {
    v128_any_true(v128_or(f64x2_lt(p, lo), f64x2_gt(p, hi)))
}

impl<'a> Earcut<'a> {
    fn clip_all<S: Search<'a>>(&mut self, ring: Ref<'a>, search: S) {
        self.earcut_linked(ring, search, false);
        self.clip_pending(search);
    }
    fn clip_pending<S: Search<'a>>(&mut self, search: S) {
        while let Some(half) = self.pending {
            self.pending = half.below;
            self.earcut_linked(half.ring, search, false);
        }
    }

    #[inline(always)]
    fn triangle(&mut self, a: Ref<'a>, b: Ref<'a>, c: Ref<'a>) {
        self.triangles[self.count] = [a.i, b.i, c.i];
        self.count += 1;
    }

    #[inline(always)]
    fn node(&self, i: u32, x: f64, y: f64) -> Ref<'a> {
        let make = |at, _| {
            let own = Link(at, PhantomData);
            Node::new(i, x, y, own, own)
        };
        &self.arena.place(1, make)[0]
    }

    /// A circular list in the requested winding.
    #[inline(always)]
    fn linked_list(&mut self, ring: &[[f64; 2]], first: usize, clockwise: bool) -> Ref<'a> {
        let n = ring.len();
        let forward = clockwise == (signed_area(ring) > 0.0);
        let nodes = self.arena.place(n, |base, k| {
            let i = if forward { k } else { n - 1 - k };
            // SAFETY: both offsets are below n.
            let link = |k| Link(unsafe { base.add(k) }, PhantomData);
            let prev = link(if k == 0 { n - 1 } else { k - 1 });
            let next = link(if k + 1 == n { 0 } else { k + 1 });
            Node::new((first + i) as u32, ring[i][0], ring[i][1], prev, next)
        });
        let last = &nodes[n - 1];
        if !equals(last, last.next()) { return last; }
        self.remove_node(last);
        last.next()
    }

    #[inline(always)]
    fn remove_node(&mut self, p: Ref<'a>) {
        let (prev, next) = (p.prev(), p.next());
        next.prev.set(prev.into());
        prev.next.set(next.into());
        if let Some(q) = p.prev_z.get() { q.next_z.set(p.next_z.get()); }
        if let Some(q) = p.next_z.get() { q.prev_z.set(p.prev_z.get()); }
        // The healed edge can leave its block's box.
        if let Some(blocks) = &mut self.blocks { blocks[prev.z.get() as usize].cover(next); }
    }

    /// Drop collinear and coincident points. With `end == start` lap the ring until nothing
    /// changes, otherwise heal only that window.
    #[inline(never)]
    fn filter_points(&mut self, start: Ref<'a>, mut end: Ref<'a>) -> Ref<'a> {
        let full = end.is(start);
        let mut p = start;
        loop {
            let mut again = false;
            if !p.is(p.next()) && !p.steiner.get()
                && (equals(p, p.next()) || area(p.prev(), p, p.next()) == 0.0)
            {
                if full || p.is(end) { end = p.prev(); }
                self.filtered_out = true;
                self.remove_node(p);
                p = p.prev();
                again = true;
            } else if full || !p.is(end) {
                p = p.next();
                again = !full;
            }
            if !again && p.is(end) { return end; }
        }
    }

    /// `lapped` if no corner from `ear` on is an ear.
    fn earcut_linked<S: Search<'a>>(&mut self, mut ear: Ref<'a>, search: S, mut lapped: bool) {
        if S::HASHED { self.index_curve(ear, search); }
        let (mut stop, mut cured) = (ear, false);
        // Nothing can block an ear of a strictly convex ring.
        let mut convex = S::HASHED && is_convex(ear);
        while !ear.prev().is(ear.next()) {
            if !lapped {
                let (prev, next) = (ear.prev(), ear.next());
                if area(prev, ear, next) < 0.0 && (convex || search.is_ear(ear)) {
                    self.triangle(prev, ear, next);
                    self.remove_node(ear);
                    ear = next;
                    stop = next;
                    continue;
                }
                convex = false;
                ear = next;
                if !ear.is(stop) { continue; }
            }
            lapped = false;
            // Each removal can expose new ears, so filter for as long as that helps.
            self.filtered_out = false;
            ear = self.filter_points(ear, ear);
            if self.filtered_out {
                stop = ear;
            } else if !cured {
                ear = self.cure_local_intersections(ear);
                stop = ear;
                cured = true;
            } else {
                return self.split_earcut(ear);
            }
        }
    }

    /// Cut a ring without holes if it is small. Otherwise nothing has happened.
    fn cut_points(&mut self, ring: &[[f64; 2]], grid: f64) -> bool {
        let n = ring.len();
        if n > Small::MAX || grid == 0.0 { return false; }
        let forward = signed_area(ring) > 0.0;
        let mut small = Small::new(self.arena, ring[0], grid);
        for k in 0..n {
            let i = if forward { k } else { n - 1 - k };
            small.push(i as u32, ring[i]);
        }
        // As in linked_list, start at the last point, or at the first if they're equal.
        let mut first = n - 1;
        if n > 1 && small.at[0] == small.at[first] { (small.n, first) = (first, 0); }
        if small.far { return false; }
        if let Some(stop) = small.clip(first, self.triangles, &mut self.count) {
            let start = self.linked_list(ring, 0, true);
            self.resume(&small, stop, if first == 0 { start } else { start.next() });
        }
        true
    }
    /// The same for a ring which holes have been merged into.
    fn cut_list(&mut self, ring: Ref<'a>, grid: f64) -> bool {
        if grid == 0.0 { return false; }
        let mut small = Small::new(self.arena, [ring.x, ring.y], grid);
        let mut p = ring;
        loop {
            if small.n == Small::MAX { return false; }
            small.push(p.i, [p.x, p.y]);
            p = p.next();
            if p.is(ring) { break; }
        }
        if small.far { return false; }
        if let Some(stop) = small.clip(0, self.triangles, &mut self.count) { self.resume(&small, stop, ring); }
        true
    }
    /// Go on where `small` found no more ears. `first` is the node of its first corner.
    #[inline(never)]
    fn resume(&mut self, small: &Small, stop: usize, first: Ref<'a>) {
        let mut nodes = [first; Small::MAX];
        for k in 1..small.n { nodes[k] = nodes[k - 1].next(); }
        let mut k = stop;
        loop {
            let next = small.next[k] as usize;
            nodes[k].next.set(nodes[next].into());
            nodes[next].prev.set(nodes[k].into());
            k = next;
            if k == stop { break; }
        }
        self.earcut_linked(nodes[stop], &NoGrid, true);
        self.clip_pending(&NoGrid);
    }

    fn cure_local_intersections(&mut self, mut start: Ref<'a>) -> Ref<'a> {
        let (mut p, mut cured) = (start, false);
        loop {
            let (a, b) = (p.prev(), p.next().next());
            if intersects(a, p, p.next(), b, false) && locally_inside(a, b) && locally_inside(b, a) {
                self.triangle(a, p, b);
                self.remove_node(p);
                self.remove_node(p.next());
                start = b;
                p = b;
                cured = true;
            }
            p = p.next();
            if p.is(start) { break; }
        }
        if cured { self.filter_points(p, p) } else { p }
    }

    /// Cut the ring along the first valid diagonal and queue both halves.
    fn split_earcut(&mut self, start: Ref<'a>) {
        let mut a = start;
        loop {
            let mut b = a.next().next();
            while !b.is(a.prev()) {
                if a.i != b.i && is_valid_diagonal(a, b) {
                    let c = self.split_polygon(a, b);
                    let a = self.filter_points(a, a.next());
                    let c = self.filter_points(c, c.next());
                    for ring in [c, a] {
                        let below = self.pending;
                        self.pending = self.arena.place(1, |_, _| Pending { ring, below }).first();
                    }
                    return;
                }
                b = b.next();
            }
            a = a.next();
            if a.is(start) { return; }
        }
    }

    /// Link two vertices with a bridge: splits one ring, or joins two.
    fn split_polygon(&mut self, a: Ref<'a>, b: Ref<'a>) -> Ref<'a> {
        let a2 = self.node(a.i, a.x, a.y);
        let b2 = self.node(b.i, b.x, b.y);
        let (an, bp) = (a.next(), b.prev());
        a.next.set(b.into());
        b.prev.set(a.into());
        a2.next.set(an.into());
        an.prev.set(a2.into());
        b2.next.set(a2.into());
        a2.prev.set(b2.into());
        bp.next.set(b2.into());
        b2.prev.set(bp.into());
        b2
    }

    fn eliminate_holes(&mut self, points: &[[f64; 2]], holes: &[u32], mut outer: Ref<'a>) -> Option<Ref<'a>> {
        let mut queue = self.arena.list(holes.len());
        for (i, first) in holes.iter().enumerate() {
            let first = *first as usize;
            let end = holes.get(i + 1).map_or(points.len(), |h| *h as usize);
            let ring = self.linked_list(&points[first..end], first, false);
            if ring.is(ring.next()) { ring.steiner.set(true); }
            queue.push(leftmost(ring));
        }
        if !sort_holes(self.arena, &mut queue) { return None; }

        let cap = self.max_nodes.div_ceil(K) + holes.len() + 2;
        self.blocks = Some(self.arena.list(cap));
        self.index_segment(outer, outer);
        for hole in queue.iter() {
            outer = self.eliminate_hole(hole, outer);
        }
        self.blocks = None;
        Some(self.filter_points(outer, outer))
    }

    fn eliminate_hole(&mut self, hole: Ref<'a>, outer: Ref<'a>) -> Ref<'a> {
        let Some(bridge) = self.find_hole_bridge(hole, outer) else { return outer };
        let reverse = self.split_polygon(bridge, hole);
        self.index_segment(bridge, reverse.next().next());
        self.filter_points(reverse.prev(), reverse);
        // Healing would drop a bridge that lies strictly between its prev and the hole.
        let a = bridge.prev();
        if area(a, bridge, hole) == 0.0
            && (a.x - bridge.x) * (hole.x - bridge.x) + (a.y - bridge.y) * (hole.y - bridge.y) < 0.0
        {
            return bridge;
        }
        self.filter_points(bridge, bridge.next())
    }

    /// Index the run head..stop in blocks of K edges. `head == stop` is the whole ring.
    fn index_segment(&mut self, head: Ref<'a>, stop: Ref<'a>) {
        let Some(blocks) = &mut self.blocks else { return };
        let mut p = head;
        loop {
            let mut b = Block { min_x: p.x, min_y: p.y, max_x: p.x, max_y: p.y, head: p, stop: p };
            for _ in 0..K {
                p.z.set(blocks.len() as i32);
                p = p.next();
                b.cover(p);
                if p.is(stop) { break; }
            }
            b.stop = p;
            blocks.push(b);
            if p.is(stop) { return; }
        }
    }

    /// David Eberly's algorithm: cast a ray left from the hole's leftmost point.
    fn find_hole_bridge(&mut self, hole: Ref<'a>, outer: Ref<'a>) -> Option<Ref<'a>> {
        if equals(hole, outer) { return Some(outer); }
        let (hx, hy) = (hole.x, hole.y);
        let mut qx = f64::NEG_INFINITY;
        let mut m = None;
        let blocks = self.blocks.as_mut()?;
        for b in blocks.iter_mut() {
            if hy < b.min_y || hy > b.max_y || b.min_x > hx || b.max_x <= qx { continue; }
            b.heal();
            let mut p = b.head;
            loop {
                let n = p.next();
                if equals(hole, n) { return Some(n); }
                if hy <= p.y && hy >= n.y && n.y != p.y {
                    let x = p.x + (hy - p.y) * (n.x - p.x) / (n.y - p.y);
                    if x <= hx && x > qx {
                        qx = x;
                        m = Some(if p.x < n.x { p } else { n });
                        if x == hx { return m; }
                    }
                }
                p = n;
                if p.is(b.stop) { break; }
            }
        }

        // If points lie in the triangle of hole, crossing and endpoint, bridge to the one
        // at the smallest angle to the ray instead.
        let mut m = m?;
        let (mx, my) = (m.x, m.y);
        let (min_y, max_y) = (min(hy, my), max(hy, my));
        let (left, right) = if hy < my { (hx, qx) } else { (qx, hx) };
        let mut tan_min = f64::INFINITY;
        for b in blocks.iter_mut() {
            if b.max_x < mx || b.min_x > hx || b.max_y < min_y || b.min_y > max_y { continue; }
            b.heal();
            let mut p = b.head;
            loop {
                if hx >= p.x && p.x >= mx && hx != p.x
                    && point_in_triangle(left, hy, mx, my, right, hy, p.x, p.y)
                {
                    let tan = (hy - p.y).abs() / (hx - p.x);
                    let touching = || p.y == hy && p.next().y == hy && p.next().x > hx;
                    if (locally_inside(p, hole) || touching())
                        && (tan < tan_min
                            || (tan == tan_min
                                && (p.x > m.x || (p.x == m.x && sector_contains_sector(m, p)))))
                    {
                        m = p;
                        tan_min = tan;
                    }
                }
                p = p.next();
                if p.is(b.stop) { break; }
            }
        }
        Some(m)
    }

    /// Interlink the ring's nodes in z-order.
    fn index_curve<S: Search<'a>>(&mut self, start: Ref<'a>, search: S) {
        let (arena, cap) = (self.arena, self.max_nodes);
        let [keys, scratch] = self.keys.get_or_insert_with(|| [arena.list(cap), arena.list(cap)]);
        keys.clear();
        let mut p = start;
        loop {
            let z = search.z(p.x, p.y);
            p.z.set(z);
            keys.push((z as u32, p));
            p = p.next();
            if p.is(start) { break; }
        }
        if keys.len() <= 32 {
            for i in 1..keys.len() {
                let key = keys[i];
                let mut j = i;
                while j > 0 && keys[j - 1].0 as i32 > key.0 as i32 {
                    keys[j] = keys[j - 1];
                    j -= 1;
                }
                keys[j] = key;
            }
        } else {
            scratch.refill(keys[0], keys.len());
            radix_pass(keys, scratch, 0);
            radix_pass(scratch, keys, 8);
            radix_pass(keys, scratch, 16);
            radix_pass(scratch, keys, 24);
        }
        let mut prev: Option<Ref<'a>> = None;
        for &(_, node) in keys.iter() {
            node.prev_z.set(prev);
            if let Some(prev) = prev { prev.next_z.set(Some(node)); }
            prev = Some(node);
        }
        if let Some(last) = prev { last.next_z.set(None); }
    }
}

fn radix_pass<'a>(src: &[Keyed<'a>], dst: &mut [Keyed<'a>], shift: u32) {
    let mut counts = [0u32; 256];
    for (z, _) in src {
        counts[(z >> shift) as usize & 255] += 1;
    }
    let mut sum = 0;
    for c in &mut counts {
        sum += core::mem::replace(c, sum);
    }
    for key in src {
        let at = &mut counts[(key.0 >> shift) as usize & 255];
        dst[*at as usize] = *key;
        *at += 1;
    }
}

/// Stable, like Array.sort. The comparator is not a strict order when a slope is NaN, which
/// takes a repeated point. Up to 63 holes repeat V8's exact comparisons. Its merges of longer
/// lists only agree in a strict order, so this returns false for the others.
fn sort_holes<'a>(arena: Scratch<'a>, queue: &mut [Ref<'a>]) -> bool {
    const RUN: usize = 63;
    if queue.len() > RUN && queue.iter().any(|p| slope(p).is_nan()) { return false; }
    for run in queue.chunks_mut(RUN) { insertion_sort(run); }
    let mut old = arena.list(queue.len());
    let mut size = RUN;
    while size < queue.len() {
        old.clear();
        for v in queue.iter() { old.push(*v); }
        for (from, to) in old.chunks(2 * size).zip(queue.chunks_mut(2 * size)) {
            let (mut a, mut b) = from.split_at(size.min(from.len()));
            for slot in to {
                let second = match (a.first(), b.first()) {
                    (Some(a), Some(b)) => compare(b, a) == Ordering::Less,
                    (a, _) => a.is_none(),
                };
                let side = if second { &mut b } else { &mut a };
                *slot = side[0];
                *side = &side[1..];
            }
        }
        size *= 2;
    }
    true
}

fn insertion_sort(queue: &mut [Ref]) {
    if queue.len() < 2 { return; }
    let descending = compare(queue[1], queue[0]) == Ordering::Less;
    let mut run = 2;
    while run < queue.len() && (compare(queue[run], queue[run - 1]) == Ordering::Less) == descending {
        run += 1;
    }
    if descending { queue[..run].reverse(); }
    for i in run..queue.len() {
        let (mut at, mut hi) = (0, i);
        while at < hi {
            let mid = at + (hi - at) / 2;
            if compare(queue[i], queue[mid]) == Ordering::Less { hi = mid } else { at = mid + 1 }
        }
        queue[at..=i].rotate_right(1);
    }
}

fn slope(p: Ref) -> f64 {
    (p.next().y - p.y) / (p.next().x - p.x)
}
/// compareXYSlope: holes meeting at a point go counterclockwise. NaN ties.
fn compare(a: Ref, b: Ref) -> Ordering {
    let sign = |d: f64| d.partial_cmp(&0.0).unwrap_or(Ordering::Equal);
    sign(a.x - b.x).then_with(|| sign(a.y - b.y)).then_with(|| sign(slope(a) - slope(b)))
}

fn leftmost<'a>(start: Ref<'a>) -> Ref<'a> {
    let (mut p, mut left) = (start, start);
    loop {
        if p.x < left.x || (p.x == left.x && p.y < left.y) { left = p; }
        p = p.next();
        if p.is(start) { return left; }
    }
}

fn is_convex(start: Ref) -> bool {
    let mut p = start;
    loop {
        if area(p.prev(), p, p.next()) >= 0.0 { return false; }
        p = p.next();
        if p.is(start) { return true; }
    }
}

#[inline(always)]
fn min(a: f64, b: f64) -> f64 {
    if a < b { a } else { b }
}
#[inline(always)]
fn max(a: f64, b: f64) -> f64 {
    if a > b { a } else { b }
}

#[inline(always)]
fn signed_area(ring: &[[f64; 2]]) -> f64 {
    let mut sum = 0.0;
    let Some(mut j) = ring.last() else { return sum };
    for i in ring {
        sum += (j[0] - i[0]) * (i[1] + j[1]);
        j = i;
    }
    sum
}

#[inline(always)]
fn area(p: Ref, q: Ref, r: Ref) -> f64 {
    (q.y - p.y) * (r.x - q.x) - (q.x - p.x) * (r.y - q.y)
}

#[inline(always)]
fn equals(a: Ref, b: Ref) -> bool {
    a.x == b.x && a.y == b.y
}

#[inline(always)]
#[allow(clippy::too_many_arguments)]
fn point_in_triangle(ax: f64, ay: f64, bx: f64, by: f64, cx: f64, cy: f64, px: f64, py: f64) -> bool {
    (cx - px) * (ay - py) >= (ax - px) * (cy - py)
        && (ax - px) * (by - py) >= (bx - px) * (ay - py)
        && (bx - px) * (cy - py) >= (cx - px) * (by - py)
}

fn sector_contains_sector(m: Ref, p: Ref) -> bool {
    area(m.prev(), m, p.prev()) < 0.0 && area(p.next(), m, m.next()) < 0.0
}

fn is_valid_diagonal(a: Ref, b: Ref) -> bool {
    let zero_length = equals(a, b)
        && area(a.prev(), a, a.next()) > 0.0
        && area(b.prev(), b, b.next()) > 0.0;
    a.next().i != b.i
        && (zero_length
            || locally_inside(a, b)
                && locally_inside(b, a)
                && (area(a.prev(), a, b.prev()) != 0.0 || area(a, b.prev(), b) != 0.0))
        && !intersects_polygon(a, b)
        && (zero_length || middle_inside(a, b))
}

fn intersects(p1: Ref, q1: Ref, p2: Ref, q2: Ref, include_boundary: bool) -> bool {
    let o1 = area(p1, q1, p2);
    let o2 = area(p1, q1, q2);
    let o3 = area(p2, q2, p1);
    let o4 = area(p2, q2, q1);
    let opposite = |a: f64, b: f64| (a > 0.0 && b < 0.0) || (a < 0.0 && b > 0.0);
    if opposite(o1, o2) && opposite(o3, o4) { return true; }
    include_boundary
        && (o1 == 0.0 && on_segment(p1, p2, q1)
            || o2 == 0.0 && on_segment(p1, q2, q1)
            || o3 == 0.0 && on_segment(p2, p1, q2)
            || o4 == 0.0 && on_segment(p2, q1, q2))
}

fn on_segment(p: Ref, q: Ref, r: Ref) -> bool {
    q.x <= max(p.x, r.x) && q.x >= min(p.x, r.x) && q.y <= max(p.y, r.y) && q.y >= min(p.y, r.y)
}

fn intersects_polygon(a: Ref, b: Ref) -> bool {
    let (min_x, max_x) = (min(a.x, b.x), max(a.x, b.x));
    let (min_y, max_y) = (min(a.y, b.y), max(a.y, b.y));
    let mut p = a;
    loop {
        let n = p.next();
        let apart = (p.x > max_x && n.x > max_x) || (p.x < min_x && n.x < min_x)
            || (p.y > max_y && n.y > max_y) || (p.y < min_y && n.y < min_y);
        if !apart && p.i != a.i && n.i != a.i && p.i != b.i && n.i != b.i && intersects(p, n, a, b, true) {
            return true;
        }
        p = n;
        if p.is(a) { return false; }
    }
}

fn locally_inside(a: Ref, b: Ref) -> bool {
    if area(a.prev(), a, a.next()) < 0.0 {
        area(a, b, a.next()) >= 0.0 && area(a, a.prev(), b) >= 0.0
    } else {
        area(a, b, a.prev()) < 0.0 || area(a, a.next(), b) < 0.0
    }
}

fn middle_inside(a: Ref, b: Ref) -> bool {
    let (px, py) = ((a.x + b.x) / 2.0, (a.y + b.y) / 2.0);
    let (mut p, mut inside) = (a, false);
    loop {
        let n = p.next();
        if (p.y > py) != (n.y > py) && px < (n.x - p.x) * (py - p.y) / (n.y - p.y) + p.x {
            inside = !inside;
        }
        p = n;
        if p.is(a) { return inside; }
    }
}

// The notice of the original, which also covers this port.
//
// ISC License
//
// Copyright (c) 2026, Mapbox
//
// Permission to use, copy, modify, and/or distribute this software for any purpose
// with or without fee is hereby granted, provided that the above copyright notice
// and this permission notice appear in all copies.
//
// THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
// REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND
// FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
// INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS
// OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER
// TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF
// THIS SOFTWARE.
