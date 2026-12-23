// Smaller copies of tiles for the WebAssembly decoder. The format is in
// docs/packed.md. Every result is decoded again with the module that ships
// and compared with the original before anyone can use it.
import {readFileSync} from 'node:fs'
import {availableParallelism} from 'node:os'
import {fileURLToPath} from 'node:url'
import {gunzipSync} from 'node:zlib'
import {Worker,isMainThread,parentPort} from 'node:worker_threads'

/** Part of every address. A new model or prior needs the next number and a
 * new magic word, since a file only decodes with the prior that made it. */
export const FORMAT=1
export const tiled=name=>/^[a-z0-9-]+\/([0-3]|paint)\/-?\d+_-?\d+\.bkt$/.test(name)

/** Opens the encoder, and the decoder that checks it. */
export async function packer(){
  const file=name=>readFileSync(fileURLToPath(new URL('../'+name,import.meta.url)))
  const [encoder,decoder]=['pack','mesh'].map(name=>new WebAssembly.Module(file('wasm/'+name+'.wasm')))
  let enc,dec
  // The reference reader of the plain format.
  const {build}=await import('esbuild')
  const out=await build({entryPoints:[fileURLToPath(new URL('../src/wire.ts',import.meta.url))],bundle:true,format:'esm',write:false})
  const {unpackTile}=await import('data:text/javascript;base64,'+Buffer.from(out.outputFiles[0].contents).toString('base64'))
  // No terrain and no angles. Unpacking uses neither.
  const words=8+2*812
  const open=()=>{
    enc=new WebAssembly.Instance(encoder).exports
    dec=new WebAssembly.Instance(decoder).exports
    const at=dec.setup(8*words)
    new Float64Array(dec.memory.buffer,at,words).fill(0)
    dec.start(at)
  }
  const place=(wasm,data)=>{
    const p=wasm.reserve(data.length)>>>0
    new Uint8Array(wasm.memory.buffer,p,data.length).set(data)
    return p
  }
  const work=data=>{
    const plain=gunzipSync(data)
    const raw=new Uint8Array(unpackTile(plain.buffer.slice(plain.byteOffset,plain.byteOffset+plain.length)))
    place(enc,raw)
    const size=enc.pack()
    if(!size||size>=data.length)return
    const small=Buffer.from(new Uint8Array(enc.memory.buffer,enc.result()>>>0,size))
    const p=place(dec,small),found=dec.unpack(p,size)>>>0
    if(!found)return
    const [from,length]=new Uint32Array(dec.memory.buffer,found,2)
    if(Buffer.compare(raw,new Uint8Array(dec.memory.buffer,from,length)))return
    return small
  }
  /** The packed file, or undefined if the original has to do. */
  return data=>{
    if(!enc)open()
    try{return work(data)}
    // An instance is of no use after a trap. The next tile gets a new one.
    catch(error){enc=undefined;throw error}
  }
}
/** Pack many files. `read` gets a name, and `write` a name and its contents,
 * which are the original bytes if packing did not work or did not help.
 * `odd` names those that made the encoder stop, which deserves a look. */
export async function pack(names,read,write){
  const queue=[...names],total={files:names.length,before:0,after:0,kept:0,odd:[]}
  const one=async()=>{
    if(!queue.length)return
    const worker=new Worker(new URL(import.meta.url))
    let failed
    const lost=new Promise((_,fail)=>{failed=fail;worker.once('error',fail);worker.once('exit',code=>fail(Error('The packer stopped with '+code)))})
    lost.catch(()=>{})
    try{
      while(queue.length){
        const name=queue.shift(),data=await read(name)
        worker.postMessage(data)
        const {small,failed}=await Promise.race([new Promise(done=>worker.once('message',done)),lost])
        if(failed)total.odd.push(name)
        if(!small)total.kept++
        total.before+=data.length
        total.after+=(small??data).length
        await write(name,small?Buffer.from(small):data)
      }
    }finally{await worker.terminate()}
  }
  await Promise.all(Array.from({length:Math.min(8,availableParallelism(),Math.ceil(names.length/50))},one))
  return total
}
if(!isMainThread){
  const work=packer()
  parentPort.on('message',async data=>{
    const small=await work
    // Not a tile at all, or one that a decoder refuses.
    try{parentPort.postMessage({small:small(Buffer.from(data))})}catch{parentPort.postMessage({failed:true})}
  })
}
