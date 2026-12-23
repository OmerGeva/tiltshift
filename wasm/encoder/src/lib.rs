//! The writing half of BK03/BP03. It compiles the same model as the decoder,
//! so the two can't drift apart. scripts/pack.mjs runs this as pack.wasm, and
//! train.rs learns the prior.
extern crate alloc;

#[path = "../../src/lattice.rs"]
pub mod lattice;
#[path = "../../src/packed.rs"]
pub mod packed;
#[path = "../../src/rans.rs"]
pub mod rans;
#[path = "../../src/stream.rs"]
pub mod stream;
pub mod math {
    pub fn floor(v: f64) -> f64 {
        v.floor()
    }
    pub fn sqrt(v: f64) -> f64 {
        v.sqrt()
    }
}

use lattice::Grid;
use packed::Prior;
use rans::enc::Enc;
use stream::{Tile, crc, halves, trees};

/// What training wants to know besides the file.
pub struct Report {
    /// Context and symbol, in order.
    pub log: Vec<(u16, u8)>,
}

/// The raster behind this tile's trees. Their order does not matter.
pub fn grid(raw: &[u8]) -> Option<Grid> {
    if raw[1] != b'K' || raw[4] < 2 {
        return None;
    }
    lattice::fit(&trees(raw), [1., 4., 8., 16.][raw[4] as usize & 3])
}

/// Pack a canonical BK01/BP01 stream.
pub fn encode(raw: &[u8], grid: Option<Grid>, prior: &Prior, log: bool) -> Result<(Vec<u8>, Report), &'static str> {
    let mut m = prior.m.clone();
    let mut e = Enc { ops: vec![], m: &mut m, map: &prior.map, rate: &prior.rate, log: log.then(Vec::new) };
    let mut t = Tile::new(raw.len(), Some(raw));
    t.open(halves(raw));
    t.grid = grid;
    t.walk(&mut e)?;
    let mut out = raw[..9].to_vec();
    out[3] = b'3';
    let mut n = raw.len();
    while n > 127 {
        out.push(n as u8 | 128);
        n >>= 7;
    }
    out.push(n as u8);
    out.extend(crc::sum(raw).to_le_bytes());
    let log = e.log.take().unwrap_or_default();
    out.extend(e.finish());
    Ok((out, Report { log }))
}
pub fn valid(raw: &[u8]) -> bool {
    raw.len() >= 9 && matches!(&raw[..4], b"BK01" | b"BP01") && raw[4] < 4
}

#[cfg(target_arch = "wasm32")]
mod host {
    use super::*;
    use std::cell::RefCell;
    thread_local! {
        static STATE: RefCell<(Option<Prior>, Vec<u8>)> = const { RefCell::new((None, vec![])) };
    }
    /// Room for a tile. `pack` replaces it with the packed file.
    #[unsafe(no_mangle)]
    pub extern "C" fn reserve(n: usize) -> *mut u8 {
        STATE.with_borrow_mut(|s| {
            s.1 = vec![0; n];
            s.1.as_mut_ptr()
        })
    }
    /// The size of the packed file, or zero.
    #[unsafe(no_mangle)]
    pub extern "C" fn pack() -> usize {
        STATE.with_borrow_mut(|(prior, data)| {
            let prior = prior.get_or_insert_with(|| Prior::read(packed::PRIOR).unwrap());
            *data = if valid(data) { encode(data, grid(data), prior, false).map(|r| r.0).unwrap_or_default() } else { vec![] };
            data.len()
        })
    }
    #[unsafe(no_mangle)]
    pub extern "C" fn result() -> *const u8 {
        STATE.with_borrow(|s| s.1.as_ptr())
    }
}
