export type Backend='auto'|'webgl2'|'webgpu';

/** Whether to ask the host for a GPU device. Phones and tablets stay on
 * WebGL 2, where WebGPU was no faster at night. Firefox has not been tested.
 * A map with a style or context attributes of its own may rely on WebGL.
 * site/ui/host.js repeats this before modules load. */
export const wantsGPU=(renderer:Backend='auto',plain=true)=>renderer==='webgpu'||renderer==='auto'&&plain&&
  !!navigator.gpu&&!/Firefox\//.test(navigator.userAgent)&&matchMedia('(hover:hover) and (pointer:fine)').matches;

/** A driver that never answers must not keep the map closed. */
export async function patient(request:Promise<GPUDevice|null>|undefined,patience=3000):Promise<GPUDevice|null|undefined> {
  if(!request)return;
  let timer:ReturnType<typeof setTimeout>|undefined,late=false;
  request.then(device=>{if(late)device?.destroy();},()=>{});
  try{return await Promise.race([request,new Promise<null>(done=>{timer=setTimeout(()=>{late=true;done(null);},patience);})]);}
  finally{clearTimeout(timer);}
}
