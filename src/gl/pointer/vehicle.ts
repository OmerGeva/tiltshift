import {rgb} from '../color';
import type {Vec3} from '../../types';
import {pointerMesh} from './mesh';

/** Triangle coordinates are right (+X), forward (+Y) and up (+Z).
 * Use one part per color. Faces should wind counterclockwise from outside. */
export interface NavigationPart {
  /** Flat xyz triples, e.g. a Float32Array. */
  positions:ArrayLike<number>;
  /** Omit for triangle soup. */
  indices?:ArrayLike<number>;
  /** Opaque #rgb or #rrggbb. */
  color:string;
  /** Keep headlamps, for example, lit after dark. */
  emissive?:boolean;
}
/** A local Wavefront OBJ. Use triangles or convex faces. The marker loads
 * geometry only and never follows material, texture or other file paths. */
export interface NavigationOBJ {
  /** OBJ text, not a URL. */
  obj:string;
  /** Y-up looks down -Z. Z-up looks along +Y. Default 'y'. */
  up?:'y'|'z';
  /** Flat paint for the entire model. Default #146eff. */
  color?:string;
}
export type NavigationModel='arrow'|'taxi'|NavigationOBJ|{parts:readonly NavigationPart[]};

const maxCorners=60000;
function objPart({obj,up='y',color='#146eff'}:NavigationOBJ):NavigationPart {
  if(typeof obj!=='string'||obj.length>2*1024*1024)throw RangeError('Expected OBJ text up to 2 MiB');
  if(up!=='y'&&up!=='z')throw RangeError('Use y or z for the OBJ up axis');
  const positions:number[]=[],indices:number[]=[];
  let line=0;
  for(const raw of obj.split(/\r\n?|\n/)){
    line++;
    const text=raw.split('#',1)[0].trim();
    if(!/^[vf]\s/.test(text))continue;
    const words=text.split(/\s+/);
    if(words[0]==='v'){
      const x=Number(words[1]),y=Number(words[2]),z=Number(words[3]);
      if(![x,y,z].every(Number.isFinite))throw RangeError('Invalid OBJ vertex on line '+line);
      if(up==='y')positions.push(x,-z,y);else positions.push(x,y,z);
    }else{
      const count=positions.length/3;
      if(words.length<4)throw RangeError('Expected an OBJ face on line '+line);
      if(indices.length+3*(words.length-3)>maxCorners)
        throw RangeError('Navigation models support up to 20,000 triangles');
      // Ignore per-corner UVs and normals. Negative references are relative
      // to the vertices defined so far. Fan-split quads and larger faces.
      let first=0,previous=0;
      for(let i=1;i<words.length;i++){
        const n=Number(words[i].split('/',1)[0]),index=n<0?count+n:n-1;
        if(!Number.isInteger(index)||index<0||index>=count)
          throw RangeError('Invalid OBJ index on line '+line);
        if(i===1)first=index;
        if(i>2)indices.push(first,previous,index);
        previous=index;
      }
    }
  }
  if(!indices.length)throw RangeError('The OBJ needs at least one face');
  return {positions,indices,color};
}

/** A small, original cab. Sweep bevels around the hood, glazing and roof
 * so the body still catches the light in a 30-pixel rear view. */
function taxi():NavigationPart[] {
  const parts:NavigationPart[]=[];
  const paint='#ffb50c',glass='#21395b',ink='#12233c',rim='#c5d9e4';
  type Ring=[z:number,x:number,back:number,front:number,bevel:number];
  function shell(color:string,rings:Ring[],emissive=false,at=0){
    const positions:number[]=[],indices:number[]=[];
    for(const [z,x,a,b,r] of rings){
      const n=positions.length/3;
      positions.push(at-x+r,a,z, at+x-r,a,z, at+x,a+r,z, at+x,b-r,z,
        at+x-r,b,z, at-x+r,b,z, at-x,b-r,z, at-x,a+r,z);
      if(n)for(let i=0;i<8;i++){
        const p=n+i,q=n+(i+1)%8;
        indices.push(p-8,q-8,p,p,q-8,q);
      }
    }
    const n=positions.length/3-8;
    for(let i=1;i<7;i++)indices.push(n,n+i,n+i+1);
    parts.push({positions,indices,color,emissive});
  }
  shell(ink,[[.09,.4,-.9,.86,.12],[.18,.464,-.98,.95,.12]]);
  shell(paint,[[.18,.464,-.98,.95,.12],[.35,.47,-.97,.94,.1],[.418,.43,-.91,.88,.1]]);
  shell(glass,[[.42,.417,-.72,.6,.12],[.648,.354,-.469,.288,.108]]);
  shell(paint,[[.648,.36,-.48,.3,.107],[.703,.32,-.433,.26,.094]]);
  shell(ink,[[.703,.198,-.116,.063,.025],[.73,.195,-.116,.063,.02]]);
  shell('#fff4c1',[[.73,.17,-.098,.05,.02],[.809,.151,-.081,.034,.02]],true);
  for(const side of [-1,1]){
    shell('#fa3825',[[.24,.105,-.984,-.953,.012],[.35,.105,-.977,-.935,.012]],true,side*.265);
    shell('#fffee7',[[.24,.09,.922,.959,.01],[.355,.09,.913,.949,.01]],true,side*.27);
    // Window pillar, mirrors and the belt between the doors.
    shell(paint,[[.415,.019,-.135,-.063,.008],[.65,.019,-.135,-.063,.008]],false,side*.378);
    shell(paint,[[.419,.048,.315,.418,.02],[.471,.045,.315,.4,.02]],false,side*.448);
    shell(ink,[[.285,.01,-.48,.47,.005],[.319,.01,-.48,.47,.005]],false,side*.463);
    for(const y of [-.635,.612]){
      for(const [radius,color,x] of [[.176,'#172033',.484],[.092,rim,.49]] as const){
        const positions:number[]=[],indices:number[]=[];
        for(let i=0;i<12;i++){
          const a=i*Math.PI/6;
          for(const offset of [.374,x])positions.push(side*offset,y+Math.cos(a)*radius,.176+Math.sin(a)*radius);
          const u=2*i,v=(u+2)%24;
          indices.push(u,v,u+1,u+1,v,v+1);
          if(i>0&&i<11)indices.push(1,u+1,v+1);
        }
        if(side<0)indices.reverse();
        parts.push({positions,indices,color});
      }
    }
  }
  return parts;
}

export type Artwork=ReturnType<typeof navigationMesh>;
/** Validate before replacing a working marker. Expand each triangle once
 * for flat normals. The original dot shares these buffers at overview scale. */
export function navigationMesh(model:NavigationModel) {
  if(model==='arrow')return;
  const parts=model==='taxi'?taxi():model&&typeof model==='object'&&'obj' in model?[objPart(model)]:model?.parts;
  if(!Array.isArray(parts)||!parts.length)throw RangeError('Provide at least one navigation model part');
  let left=Infinity,right=-Infinity,back=Infinity,front=-Infinity,bottom=Infinity,top=-Infinity;
  let corners=0;
  const body:number[]=[],indices:number[]=[];
  for(const {positions:p,indices:ix,color,emissive} of parts){
    const tint=rgb(color),n=ix?.length??p?.length/3;
    if(!p||!Number.isSafeInteger(p.length)||p.length%3||!Number.isSafeInteger(n)||n<3||n%3)
      throw RangeError('Expected xyz vertices and complete triangles');
    if((corners+=n)>maxCorners)throw RangeError('Navigation models support up to 20,000 triangles');
    const point=(i:number):Vec3=>{
      const v=ix?ix[i]:i;
      if(!Number.isInteger(v)||v<0||3*v+2>=p.length)throw RangeError('Invalid navigation vertex index');
      const x=p[3*v],y=p[3*v+1],z=p[3*v+2];
      if(!Number.isFinite(x)||!Number.isFinite(y)||!Number.isFinite(z))throw RangeError('Invalid navigation vertex');
      left=Math.min(left,x);right=Math.max(right,x);back=Math.min(back,y);front=Math.max(front,y);
      bottom=Math.min(bottom,z);top=Math.max(top,z);
      return [x,y,z];
    };
    for(let i=0;i<n;i+=3){
      const a=point(i),b=point(i+1),c=point(i+2);
      const x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],u=c[0]-a[0],v=c[1]-a[1],w=c[2]-a[2];
      const nx=y*w-z*v,ny=z*u-x*w,nz=x*v-y*u,d=Math.hypot(nx,ny,nz);
      if(!Number.isFinite(d))throw RangeError('Invalid navigation triangle');
      if(!d)continue;
      for(const vertex of [a,b,c]){
        indices.push(body.length/10);
        body.push(...vertex,nx/d,ny/d,nz/d,emissive?4:3,...tint);
      }
    }
  }
  if(!body.length)throw RangeError('Navigation model has no visible faces');
  // Uniform fit, with room for the contact shadow and the highest pitch.
  const scale=1/Math.max(right-left,(front-back)/2,(top-bottom)/.86);
  const x=left+(right-left)/2,y=back+(front-back)/2;
  for(let i=0;i<body.length;i+=10){
    body[i]=(body[i]-x)*scale;body[i+1]=(body[i+1]-y)*scale;body[i+2]=(body[i+2]-bottom)*scale+.012;
  }
  const start=body.length/10;
  for(let j=0;j<2;j++)for(let i=0;i<32;i++){
    const angle=i*Math.PI/16,dx=Math.cos(angle),dy=Math.sin(angle),r=j?1.2:.65;
    body.push(dx*r*(right-left)*scale*.55,dy*r*(front-back)*scale*.52,0,0,0,1,j?-1:-2,dx,dy,r);
    const a=start+i,b=start+(i+1)%32;
    if(j)indices.push(a,b,a+32,b,b+32,a+32);
    else if(i>0&&i<31)indices.push(start,a,b);
  }
  const arrow=pointerMesh(),vertices=new Float32Array(arrow.vertices.length+body.length);
  vertices.set(arrow.vertices);vertices.set(body,arrow.vertices.length);
  const all=new Uint16Array(arrow.indices.length+indices.length);
  all.set(arrow.indices);
  for(let i=0;i<indices.length;i++)all[arrow.indices.length+i]=indices[i]+arrow.vertices.length/10;
  return {vertices,indices:all,split:arrow.indices.length};
}
