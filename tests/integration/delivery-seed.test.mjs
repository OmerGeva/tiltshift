import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {hash} from 'node:crypto'
import {mkdtemp,mkdir,readFile,rm,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {brotliCompressSync,brotliDecompressSync,constants} from 'node:zlib'

test('a shared compression seed must decode to the exact source asset',async t=>{
  const root=await mkdtemp(join(tmpdir(),'delivery-seed-')),source=Buffer.from('const example=1;\n'.repeat(800))
  t.after(()=>rm(root,{recursive:true,force:true}))
  await mkdir(join(root,'site'))
  await mkdir(join(root,'seed'))
  await writeFile(join(root,'site','one.js'),source)
  await writeFile(join(root,'site','two.js'),source)
  const module=new URL('../../scripts/delivery.mjs',import.meta.url).href
  const run=()=>execFileSync(process.execPath,['--input-type=module','-e',`import {pack} from ${JSON.stringify(module)};await pack("site")`],
    {cwd:root,env:{...process.env,DELIVERY_SEED:join(root,'seed')}})
  const path=join(root,'seed',hash('sha256',source)+'.br')
  await writeFile(path,brotliCompressSync(Buffer.from('other content')))
  run()
  const first=await readFile(join(root,'site','one.js.br'))
  assert.deepEqual(brotliDecompressSync(first),source)
  assert.deepEqual(first,await readFile(join(root,'site','two.js.br')))
  await rm(join(root,'.cache'),{recursive:true})
  const valid=brotliCompressSync(source,{params:{[constants.BROTLI_PARAM_QUALITY]:4}})
  await writeFile(path,valid)
  run()
  assert.deepEqual(await readFile(join(root,'site','one.js.br')),valid)
})
