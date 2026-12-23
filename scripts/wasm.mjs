// Compile the tile decoder in wasm/ to wasm/mesh.wasm, and the encoder in
// wasm/encoder/ to wasm/pack.wasm. Both are checked in so that everyone else
// can build the SDK and publish tiles without Rust.
//   npm run wasm             build and replace the binary
//   npm run wasm -- --check  fail if the binary doesn't match its source
import {spawnSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {readFileSync,readdirSync,writeFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';

const root=fileURLToPath(new URL('../wasm/',import.meta.url));
export const VERSION='1.90.0';
const TARGET='wasm32-unknown-unknown';

/** Digest of everything which decides the binary. Needs no compiler. */
export function sources() {
  const hash=createHash('sha256').update(VERSION);
  const list=dir=>readdirSync(root+dir).sort().map(f=>dir+'/'+f);
  for(const file of ['Cargo.toml','Cargo.lock','.cargo/config.toml',...list('src'),
    'encoder/Cargo.toml','encoder/Cargo.lock',...list('encoder/src')])
    hash.update('\0'+file+'\0').update(file.endsWith('.bin')?readFileSync(root+file):readFileSync(root+file,'utf8').replaceAll('\r\n','\n'));
  return hash.digest('hex');
}
/** The right compiler with its wasm target, if installed. Never installs one. */
export function compiler() {
  const run=(...args)=>spawnSync('rustc',args,{encoding:'utf8',cwd:root,env:{...process.env,RUSTUP_AUTO_INSTALL:'0'}});
  if(run('--version').stdout?.split(' ')[1]!==VERSION)return false;
  return run('--print','target-libdir','--target',TARGET).status===0
    && readdirSync(run('--print','sysroot').stdout.trim()+'/lib/rustlib').includes(TARGET);
}
const sha=code=>createHash('sha256').update(code).digest('hex');
/** What mesh.sha256 holds: the source, and the binaries built from it. */
export const record=({mesh,pack})=>`${sources()} source\n${sha(mesh)} mesh.wasm\n${sha(pack)} pack.wasm\n`;
/** The checked-in binaries. */
export const binaries=()=>({mesh:readFileSync(root+'mesh.wasm'),pack:readFileSync(root+'pack.wasm')});
export const compile=()=>({mesh:cargo('','tiltshift_mesh'),pack:cargo('encoder','tiltshift_pack')});
function cargo(crate,name) {
  // Paths of this checkout must not leak into the binary.
  const target=join(tmpdir(),'tiltshift-wasm-'+createHash('sha256').update(root+crate).digest('hex').slice(0,12));
  const {RUSTFLAGS,CARGO_ENCODED_RUSTFLAGS,...env}=process.env;
  const {status,signal,error}=spawnSync('cargo',['build','--release','--lib','--locked','--offline','--quiet','--target-dir',target],
    {cwd:root+crate,stdio:'inherit',env:{...env,CARGO_INCREMENTAL:'0',RUSTUP_AUTO_INSTALL:'0'}});
  // No status means that cargo never ran or was stopped. An older build may be there.
  if(status!==0)throw Error('cargo build failed: '+(error?.message??signal??'exit '+status));
  return readFileSync(join(target,TARGET,'release/'+name+'.wasm'));
}

if(process.argv[1]===fileURLToPath(import.meta.url)) {
  if(!compiler())throw Error(`Needs Rust ${VERSION} with the ${TARGET} target`);
  const code=compile();
  if(process.argv.includes('--check')) {
    const have=binaries();
    if(!code.mesh.equals(have.mesh)||!code.pack.equals(have.pack)||record(code)!==readFileSync(root+'mesh.sha256','utf8').replaceAll('\r\n','\n'))
      throw Error('wasm/ is stale. Run npm run wasm');
  } else {
    writeFileSync(root+'mesh.wasm',code.mesh);
    writeFileSync(root+'pack.wasm',code.pack);
    writeFileSync(root+'mesh.sha256',record(code));
  }
  console.log(`mesh.wasm ${code.mesh.length} B · pack.wasm ${code.pack.length} B`);
}
