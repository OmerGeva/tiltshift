import {Uniforms,image,sceneFormat} from './device';
import {blocks} from './programs';
import type {Kit} from './engine';

/** The same two scales of glow as src/gl/bloom.ts. */
export class Bloom {
  private targets:GPUTexture[];
  private steps:{pass:GPUBindGroup;target:GPUTextureView}[]=[];
  private uniforms:Uniforms[]=[];
  private source?:GPUTexture;
  get near(){return this.targets[0];}
  get far(){return this.targets[2];}
  constructor(private kit:Kit,w:number,h:number) {
    const factor=Math.max(2,Math.round(Math.max(w,h)/575));
    this.targets=[factor,factor,factor*3,factor*3].map(s=>image(kit.device,Math.ceil(w/s),Math.ceil(h/s),sceneFormat));
  }
  private prepare(source:GPUTexture) {
    if(this.source===source)return;
    this.source=source;
    const {device,linear,programs}=this.kit,[near,tmp,far,wide]=this.targets;
    for(const u of this.uniforms)u.destroy();
    this.uniforms=[];
    this.steps=([[source,near,.25,.25],[near,tmp,1,0],[tmp,near,0,1],[near,wide,1,0],[wide,far,0,1]] as const)
      .map(([from,to,x,y],i)=>{
        const uniforms=new Uniforms(device,blocks.bloom);
        uniforms.set({extract:!i,stepBy:[x/to.width,y/to.height]});
        this.uniforms.push(uniforms);
        return {target:to.createView(),pass:device.createBindGroup({layout:programs.bloom().getBindGroupLayout(0),entries:[
          {binding:0,resource:{buffer:uniforms.buffer}},{binding:1,resource:linear},{binding:2,resource:from.createView()}]})};
      });
  }
  render(encoder:GPUCommandEncoder,source:GPUTexture) {
    this.prepare(source);
    for(const {pass:group,target} of this.steps){
      const pass=encoder.beginRenderPass({label:'bloom',colorAttachments:[{view:target,loadOp:'clear',storeOp:'store'}]});
      pass.setPipeline(this.kit.programs.bloom());
      pass.setBindGroup(0,group);
      pass.draw(3);pass.end();
    }
  }
  destroy(){for(const t of this.targets)t.destroy();for(const u of this.uniforms)u.destroy();}
}
