//! Bump allocation over linear memory. A tile takes what it needs, and the
//! next tile starts over at the same address. Running out of memory traps.
use core::alloc::{GlobalAlloc, Layout};
use core::arch::wasm32::{memory_grow, memory_size, unreachable};
use core::cell::Cell;
use core::mem::{MaybeUninit, align_of, size_of};
use core::ops::{Deref, DerefMut};
use core::ptr::{self, NonNull};
use core::slice;

const PAGE: usize = 65536;

/// Types for which every bit pattern is a value, so recycled memory is readable.
/// # Safety
/// No padding, niches or drop glue.
pub unsafe trait Pod: Copy {}
unsafe impl Pod for u8 {}
unsafe impl Pod for i16 {}
unsafe impl Pod for u16 {}
unsafe impl Pod for u32 {}
unsafe impl Pod for f32 {}
unsafe impl Pod for f64 {}
unsafe impl<T: Pod, const N: usize> Pod for [T; N] {}

pub struct Arena {
    /// First free byte. Zero until first use.
    next: Cell<usize>,
    /// End of the blocks which outlive a scope.
    floor: Cell<usize>,
    /// Size of linear memory.
    end: Cell<usize>,
}
// SAFETY: the module is built without threads.
unsafe impl Sync for Arena {}

unsafe extern "C" {
    static __heap_base: u8;
}

impl Arena {
    pub const fn new() -> Self {
        Self { next: Cell::new(0), floor: Cell::new(0), end: Cell::new(0) }
    }
    /// The current position, for `rewind`.
    pub fn mark(&self) -> usize {
        self.next.get()
    }
    /// Free everything allocated since `mark`. Zero frees everything.
    /// # Safety
    /// Nothing allocated since then may be used afterwards.
    pub unsafe fn rewind(&self, mark: usize) {
        self.next.set(mark);
        self.floor.set(mark);
    }

    #[inline]
    fn bump(&self, bytes: usize, align: usize) -> usize {
        let mut at = self.next.get();
        if at == 0 {
            at = &raw const __heap_base as usize;
        }
        at = (at + align - 1) & !(align - 1);
        // Sizes come from u32 lengths, so guard the 32-bit address space.
        let Some(next) = at.checked_add(bytes) else { unreachable() };
        if next > self.end.get() {
            self.grow(next);
        }
        self.next.set(next);
        at
    }
    #[cold]
    #[inline(never)]
    fn grow(&self, need: usize) {
        let (have, want) = (memory_size(0), need.div_ceil(PAGE));
        // Each growth detaches the host's views, so grow in strides.
        if want > have
            && memory_grow(0, (want - have).max(have / 4)) == usize::MAX
            && memory_grow(0, want - have) == usize::MAX
        {
            unreachable();
        }
        self.end.set(memory_size(0) * PAGE);
    }
    fn array<T>(&self, n: usize) -> NonNull<T> {
        const { assert!(!core::mem::needs_drop::<T>()) }
        let Some(bytes) = n.checked_mul(size_of::<T>()) else { unreachable() };
        let at = self.bump(bytes, align_of::<T>().max(16));
        // SAFETY: an address at or above __heap_base is not null.
        unsafe { NonNull::new_unchecked(at as *mut T) }
    }

    /// A slice with arbitrary contents, aligned to 16 bytes.
    #[allow(clippy::mut_from_ref)]
    pub fn slice<T: Pod>(&self, n: usize) -> &mut [T] {
        let p = self.array::<T>(n);
        self.floor.set(self.next.get());
        // SAFETY: fresh, aligned, in bounds, and any contents are a valid Pod.
        unsafe { slice::from_raw_parts_mut(p.as_ptr(), n) }
    }

    /// Run `f` with scratch space which is free again afterwards. Blocks taken
    /// from the arena itself or by a growing `Buf` meanwhile stay intact.
    pub fn scope<R>(&self, f: impl for<'t> FnOnce(Scratch<'t>) -> R) -> R {
        let mark = self.next.get();
        let result = f(Scratch(self));
        self.next.set(mark.max(self.floor.get()));
        result
    }
}

/// `alloc` collections live in the arena too, and are free with the next tile.
struct Heap;
#[global_allocator]
static HEAP: Heap = Heap;
// SAFETY: blocks are fresh, aligned and in bounds. A rewind is unsafe and
// promises that nothing older is in use.
unsafe impl GlobalAlloc for Heap {
    unsafe fn alloc(&self, l: Layout) -> *mut u8 {
        let at = crate::ARENA.bump(l.size(), l.align().max(16));
        crate::ARENA.floor.set(crate::ARENA.next.get());
        at as *mut u8
    }
    unsafe fn dealloc(&self, _: *mut u8, _: Layout) {}
}

/// Allocations which end with the scope that supplied this handle.
#[derive(Clone, Copy)]
pub struct Scratch<'t>(&'t Arena);

impl<'t> Scratch<'t> {
    /// A slice with arbitrary contents, aligned to 16 bytes.
    pub fn slice<T: Pod>(self, n: usize) -> &'t mut [T] {
        let p = self.0.array::<T>(n);
        // SAFETY: as in Arena::slice. The scope outlives 't.
        unsafe { slice::from_raw_parts_mut(p.as_ptr(), n) }
    }
    /// Place `n` values which may hold the addresses of each other. `make`
    /// receives the address of the first value, which it can offset but not
    /// read, and an index. All are initialized once this returns.
    #[inline(always)]
    pub fn place<T>(self, n: usize, make: impl Fn(NonNull<T>, usize) -> T) -> &'t [T] {
        let p = self.0.array::<T>(n);
        for i in 0..n {
            // SAFETY: fresh, aligned and in bounds. No reference exists yet.
            unsafe { ptr::write(p.as_ptr().add(i), make(p, i)) };
        }
        // SAFETY: every value was written above.
        unsafe { slice::from_raw_parts(p.as_ptr(), n) }
    }
    pub fn list<T: Copy>(self, cap: usize) -> List<'t, T> {
        let p = self.0.array::<MaybeUninit<T>>(cap);
        // SAFETY: fresh, aligned, in bounds, and MaybeUninit needs no initialization.
        List { room: unsafe { slice::from_raw_parts_mut(p.as_ptr(), cap) }, len: 0 }
    }
}

/// Fixed-capacity vector in a scope. Exceeding the capacity traps.
pub struct List<'t, T: Copy> {
    room: &'t mut [MaybeUninit<T>],
    len: usize,
}
impl<T: Copy> List<'_, T> {
    #[inline]
    pub fn push(&mut self, v: T) {
        self.room[self.len].write(v);
        self.len += 1;
    }
    pub fn clear(&mut self) {
        self.len = 0;
    }
    /// Make the contents a copy of `v` repeated `n` times.
    pub fn refill(&mut self, v: T, n: usize) {
        self.room[..n].fill(MaybeUninit::new(v));
        self.len = n;
    }
}
impl<T: Copy> Deref for List<'_, T> {
    type Target = [T];
    #[inline(always)]
    fn deref(&self) -> &[T] {
        // SAFETY: push and refill initialized the first `len` items.
        unsafe { slice::from_raw_parts(self.room.as_ptr().cast(), self.len) }
    }
}
impl<T: Copy> DerefMut for List<'_, T> {
    #[inline(always)]
    fn deref_mut(&mut self) -> &mut [T] {
        // SAFETY: as in deref.
        unsafe { slice::from_raw_parts_mut(self.room.as_mut_ptr().cast(), self.len) }
    }
}

/// Growing vector in the arena. The last block grows in place. Any other
/// moves to the end, and its old block is free with the next tile.
pub struct Buf<'a, T: Copy> {
    arena: &'a Arena,
    at: NonNull<T>,
    len: usize,
    cap: usize,
}
impl<'a, T: Copy> Buf<'a, T> {
    pub fn new(arena: &'a Arena) -> Self {
        Self { arena, at: NonNull::dangling(), len: 0, cap: 0 }
    }
    pub fn with_capacity(arena: &'a Arena, cap: usize) -> Self {
        let mut b = Self::new(arena);
        b.grow(cap);
        b
    }
    #[inline(always)]
    pub fn push(&mut self, v: T) {
        if self.len == self.cap {
            self.grow(1);
        }
        // SAFETY: there is room for one more.
        unsafe { self.at.as_ptr().add(self.len).write(v) };
        self.len += 1;
    }
    /// Drop all items past the first `n`.
    #[inline(always)]
    pub fn truncate(&mut self, n: usize) {
        self.len = self.len.min(n);
    }
    #[inline(always)]
    pub fn clear(&mut self) {
        self.len = 0;
    }
    /// The contents, for as long as the arena lives.
    pub fn finish(self) -> &'a mut [T] {
        // SAFETY: the first `len` items are initialized and `self` is gone.
        unsafe { slice::from_raw_parts_mut(self.at.as_ptr(), self.len) }
    }
    #[cold]
    #[inline(never)]
    fn grow(&mut self, extra: usize) {
        let cap = (self.len + extra).max(self.cap * 2).max(16);
        let arena = self.arena;
        let end = self.at.as_ptr() as usize + self.cap * size_of::<T>();
        if self.cap != 0 && end == arena.next.get() {
            arena.bump((cap - self.cap) * size_of::<T>(), 1);
        } else {
            let to = arena.array::<T>(cap);
            // SAFETY: the new block is larger and separate from the old.
            unsafe { ptr::copy_nonoverlapping(self.at.as_ptr(), to.as_ptr(), self.len) };
            self.at = to;
        }
        self.cap = cap;
        arena.floor.set(arena.next.get());
    }
}
impl<T: Copy> Deref for Buf<'_, T> {
    type Target = [T];
    #[inline(always)]
    fn deref(&self) -> &[T] {
        // SAFETY: push initialized the first `len` items.
        unsafe { slice::from_raw_parts(self.at.as_ptr(), self.len) }
    }
}
impl<T: Copy> DerefMut for Buf<'_, T> {
    #[inline(always)]
    fn deref_mut(&mut self) -> &mut [T] {
        // SAFETY: as in deref.
        unsafe { slice::from_raw_parts_mut(self.at.as_ptr(), self.len) }
    }
}
