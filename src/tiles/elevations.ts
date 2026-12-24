import {readRelief,type Relief} from '../terrain';
import type {CityManifest} from '../types';

export interface HeightWindow {
  bounds:[number,number,number,number];
  core:string;
  rest:string;
}
export function restore(core:Relief,rest:Relief) {
  if(core.width!==rest.width||core.height!==rest.height||core.x!==rest.x||core.y!==rest.y||
    core.step!==rest.step||core.detail&&rest.detail&&core.detail.scale!==rest.detail.scale)
    throw Error('Mismatched elevation grids');
  for(let i=0;i<core.values.length;i++)core.values[i]+=rest.values[i];
  if(core.detail&&rest.detail)for(const [id,patch] of rest.detail.offsets)core.detail.offsets.set(id,patch);
  else if(rest.detail)core.detail=rest.detail;
  return core;
}

/** The preview uses a subset. Finish the survey once, either at the first
 * off-screen sample or while the host is downloading. */
export function staging(part:HeightWindow,full:string,manifest:Promise<{city:CityManifest;bytes:number}>,signal:AbortSignal,
  asset:(url:string,signal:AbortSignal)=>Promise<Response>,silence=4000){
  async function load(url:string){
    signal.throwIfAborted();
    // Bound a stalled optional request, even mid-body. Slow links that
    // continue delivering bytes keep their progress.
    const request=new AbortController(),stop=()=>request.abort();
    let timer:ReturnType<typeof setTimeout>;
    const progress=()=>{clearTimeout(timer);timer=setTimeout(stop,silence);};
    signal.addEventListener('abort',stop,{once:true});
    progress();
    try{
      const response=await asset(url,request.signal);
      if(!response.body)throw Error('Missing elevation data');
      const body=response.body.pipeThrough(new TransformStream<Uint8Array,Uint8Array>({
        transform(chunk,stream){progress();stream.enqueue(chunk);}
      }),{signal:request.signal});
      const data=await new Response(body).arrayBuffer();
      return {grid:await readRelief(data),bytes:data.byteLength};
    }finally{
      clearTimeout(timer!);
      signal.removeEventListener('abort',stop);
    }
  }
  let whole=false;
  const partial=load(part.core).catch(()=>{
    signal.throwIfAborted();
    whole=true;
    return load(full);
  });
  const city=Promise.all([manifest,partial]).then(([data,core])=>{
    data.city.relief=core.grid;
    data.bytes=core.bytes;
    return data;
  });
  let expanded:Promise<void>|undefined;
  async function expand(){
    const data=await city;
    if(whole)return;
    try{
      const tail=await load(part.rest);
      // Keep the sample buffers, but give the completed grid a new
      // identity so cached landmark heights see the new data.
      data.city.relief={...restore(data.city.relief!,tail.grid)};
      data.bytes+=tail.bytes;
    }catch{
      signal.throwIfAborted();
      const all=await load(full);
      data.city.relief=all.grid;
      data.bytes+=all.bytes;
    }
  }
  return {city,elevations:{bounds:part.bounds,finish:()=>expanded??=expand()}};
}
