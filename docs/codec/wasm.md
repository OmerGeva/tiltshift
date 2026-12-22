# The WebAssembly tile decoder

The worker builds city tiles, overviews and landmark models in Rust, compiled to `wasm/mesh.wasm`. `src/wasm.ts` is the host side. One call takes an unzipped file, with the masks of a tile or the position of a model, and returns every final buffer. Terrain, replaced roads and the sine tables are uploaded once per city.

`src/decode.ts` stays the reference. The worker uses it when WebAssembly or SIMD is missing, when a page's CSP blocks compilation, after a trap, and for any file the module turns down. It also words the error for a malformed file. A strict CSP needs `'wasm-unsafe-eval'` in the policy that covers the worker for the faster path. Without it the map looks the same, though the browser may log a violation.

## Changing it

You need Rust 1.90.0 with the `wasm32-unknown-unknown` target only to edit `wasm/`. Change the TypeScript and the Rust together, then run the following.

```sh
npm run wasm             # rebuild wasm/mesh.wasm and its source digest
npm run wasm -- --check  # compare the binary with a fresh build
FUZZ=20000 node --test tests/codec/*.test.mjs
npm run build && BROWSER=webkit node tests/codec/browser.mjs
```

`npm test` compares real, random and damaged files in both decoders, bit for bit. It checks the source digest everywhere, and rebuilds the binary where that compiler is installed. The last command runs the worker in a real browser under three policies, and compares with TypeScript in Node.

## Memory

Each tile starts at the same address, so memory is reused. Linear memory can't shrink. After a tile that leaves it above 32 MB, the worker drops the instance and opens a new one from the compiled module. The module can never exceed 256 MB. Past that it traps, and TypeScript takes the tile.
