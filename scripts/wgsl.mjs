// Derive src/gpu/shading.ts from the GLSL in src/gl, so both renderers share
// one description of every material. Run `node scripts/wgsl.mjs` after a
// shader edit. `--check` only reports whether the output is current.
//
// It reads the subset of GLSL that these shaders use. Uniforms, inputs and
// outputs become private variables that the entry points in src/gpu fill.
// texture(name,p) becomes sample_name(p), which src/gpu/programs.ts supplies.
import {build} from 'esbuild';
import {readFile,writeFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';

const types={float:'f32',int:'i32',uint:'u32',bool:'bool',vec2:'vec2f',vec3:'vec3f',vec4:'vec4f',
  ivec2:'vec2i',mat2:'mat2x2f',mat3:'mat3x3f',mat4:'mat4x4f',void:''};
const renamed={dFdx:'dpdx',mod:'modulo',gl_FragCoord:'fragCoord',gl_FragDepth:'fragDepth',gl_Position:'clipPosition',
  gl_VertexID:'vertexIndex',ref:'image_',pass:'pass_',target:'target_'};
const reserved=/^(active|common|final|filter|layout|static|shared|smooth|precise|resource|self|sample|var|let|fn|struct|private|storage|workgroup|loop|ptr|array|from|with|where|type|move|new|do|meta|mod|macro|set|get|yield|super|regardless|premerge|handle|precise)$/;
const name=id=>renamed[id]??(reserved.test(id)?id+'_':id);
const assign=/^(=|\+=|-=|\*=|\/=)$/;

function tokenize(source) {
  const text=source.replace(/\/\/[^\n]*/g,'').replace(/^\s*(#|invariant ).*$/gm,'');
  return text.match(/(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|\w+|<<|>>|\+\+|--|&&|\|\||[-+*/<>=!]=|\S/g)??[];
}
/** Index of the bracket that closes the one at i. */
function close(t,i) {
  let depth=0;
  for(let j=i;j<t.length;j++){
    if('([{'.includes(t[j]))depth++;
    else if(')]}'.includes(t[j])&&!--depth)return j;
  }
  throw Error('Unbalanced '+t.slice(i,i+12).join(' '));
}
function find(t,test,from=0) {
  for(let i=from;i<t.length;i++){
    if('([{'.includes(t[i])){i=close(t,i);continue;}
    if(test(t[i]))return i;
  }
  return -1;
}
function split(t,by=',') {
  const parts=[];
  for(;;){
    const i=find(t,a=>a===by);
    if(i<0)break;
    parts.push(t.slice(0,i));t=t.slice(i+1);
  }
  if(t.length)parts.push(t);
  return parts;
}

export function convert(source) {
  let t=tokenize(source),pointers=new Set();
  const uniforms=[],varyings=[],outputs=[],code=[],outs={};
  // Learn the signatures first. A call passes the address of an out argument.
  for(let i=0;i<t.length;i++)if(types[t[i]]!==undefined&&t[i+2]==='('&&t[close(t,i+2)+1]==='{')
    outs[t[i+1]]=split(t.slice(i+3,close(t,i+2))).map(p=>p[0]==='out');

  function expr(tokens) {
    const q=find(tokens,a=>a==='?');
    if(q>=0){
      let depth=1,c=q;
      while(depth){
        c=find(tokens,a=>a==='?'||a===':',c+1);
        depth+=tokens[c]==='?'?1:-1;
      }
      return `select(${expr(tokens.slice(c+1))},${expr(tokens.slice(q+1,c))},${expr(tokens.slice(0,q))})`;
    }
    let out='';
    for(let i=0;i<tokens.length;i++){
      const a=tokens[i];
      if(a==='('||a==='['){
        const end=close(tokens,i);
        out+=a+split(tokens.slice(i+1,end)).map(expr).join(',')+tokens[end];
        i=end;continue;
      }
      if(!/^[A-Za-z_]/.test(a)||tokens[i-1]==='.'){out+=/^[-+*/<>=!&|]+$/.test(a)?' '+a+' ':a;continue;}
      if(tokens[i+1]!=='('){out+=pointers.has(a)?`(*${name(a)})`:name(a);continue;}
      const end=close(tokens,i+1),args=split(tokens.slice(i+2,end));
      i=end;
      if(a==='texture'||a==='textureSize')
        out+=(a==='texture'?'sample_':'size_')+args[0][0]+'('+(a==='texture'?args.slice(1).map(expr).join(','):'')+')';
      else if(a==='dFdy')out+='(-dpdy('+expr(args[0])+'))';
      else out+=(types[a]??name(a))+'('+args.map((v,j)=>(outs[a]?.[j]?'&':'')+expr(v)).join(',')+')';
    }
    return out;
  }
  function simple(s) {
    if(s[0]==='const')return split(s.slice(2)).map(d=>`const ${name(d[0])}:${types[s[1]]}=${expr(d.slice(2))};`).join('');
    if(types[s[0]]&&/^[A-Za-z_]/.test(s[1]))return split(s.slice(1)).map(d=>
      `var ${name(d[0])}:${types[s[0]]}${d.length>1?'='+expr(d.slice(2)):''};`).join('');
    if(s[0]==='return')return s.length>1?`return ${expr(s.slice(1))};`:'return;';
    if(s.length===1)return s[0]+';';
    const i=find(s,a=>assign.test(a));
    if(i<0)return expr(s)+';';
    const next=find(s,a=>a==='=',i+1);
    if(next>=0)return simple(s.slice(i+1))+simple([...s.slice(0,i+1),...s.slice(i+1,next)]);
    const left=expr(s.slice(0,i)),right=expr(s.slice(i+1));
    // WGSL assigns one component at a time.
    const swizzle=/^(.*)\.([xyzw]{2,3})$/.exec(left);
    if(!swizzle)return `${left}${s[i]}${right};`;
    return `{let v=${right};${[...swizzle[2]].map((c,k)=>`${swizzle[1]}.${c}${s[i]}v.${'xyz'[k]};`).join('')}}`;
  }
  function block(b,pad) {
    let out='';
    while(b.length){
      let text;
      [text,b]=statement(b,pad);
      if(text)out+=pad+text+'\n';
    }
    return out;
  }
  function body(b,pad) {
    const [text,rest]=b[0]==='{'?[block(b.slice(1,close(b,0)),pad+'  '),b.slice(close(b,0)+1)]:
      (([s,r])=>[pad+'  '+s+'\n',r])(statement(b,pad+'  '));
    return ['{\n'+text+pad+'}',rest];
  }
  function statement(b,pad) {
    if(b[0]===';')return ['',b.slice(1)];
    if(b[0]==='{')return body(b,pad);
    if(b[0]==='if'){
      const end=close(b,1);
      let [text,rest]=body(b.slice(end+1),pad);
      text=`if(${expr(b.slice(2,end))})`+text;
      if(rest[0]==='else'){
        const [other,tail]=rest[1]==='if'?statement(rest.slice(1),pad):body(rest.slice(1),pad);
        text+='else '+other;rest=tail;
      }
      return [text,rest];
    }
    if(b[0]==='for'){
      const end=close(b,1),[a,c,d]=split(b.slice(2,end),';');
      const [text,rest]=body(b.slice(end+1),pad);
      return [`for(${simple(a)}${expr(c)};${d.join('')})`+text,rest];
    }
    const end=find(b,a=>a===';');
    return [simple(b.slice(0,end)),b.slice(end+1)];
  }

  while(t.length){
    if(t[0]===';'){t=t.slice(1);continue;}
    if(t[0]==='precision'){t=t.slice(find(t,a=>a===';')+1);continue;}
    if(types[t[0]]!==undefined&&t[2]==='('){
      const end=close(t,2),last=close(t,end+1);
      const inner=t.slice(end+2,last),copies=[];
      pointers=new Set();
      const params=split(t.slice(3,end)).map(p=>{
        const [type,id]=p.slice(-2);
        if(p[0]==='out'){pointers.add(id);return `${name(id)}:ptr<function,${types[type]}>`;}
        // Parameters are constants in WGSL.
        const written=inner.some((a,i)=>a===id&&inner[i-1]!=='.'&&
          (assign.test(inner[i+1])||inner[i+1]==='.'&&assign.test(inner[i+3])));
        if(written)copies.push(`  var ${name(id)}=${id}_in;\n`);
        return `${written?id+'_in':name(id)}:${types[type]}`;
      });
      code.push(`fn ${t[1]}(${params.join(',')})${t[0]==='void'?'':'->'+types[t[0]]}{\n${copies.join('')}${block(inner,'  ')}}`);
      t=t.slice(last+1);continue;
    }
    const end=find(t,a=>a===';');
    let d=t.slice(0,end);
    t=t.slice(end+1);
    if(d[0]==='const'){code.push(simple(d));continue;}
    let location;
    if(d[0]==='layout'){location=Number(d[4]);d=d.slice(close(d,1)+1);}
    const flat=d[0]==='flat';
    if(flat)d=d.slice(1);
    const kind=d[0];
    d=d.filter(a=>!/^(uniform|in|out|highp)$/.test(a));
    if(d[0].startsWith('sampler'))continue;
    for(const [id] of split(d.slice(1))){
      (kind==='uniform'?uniforms:kind==='out'?outputs:varyings).push({name:name(id),type:types[d[0]],flat,location});
    }
  }
  return {uniforms,inputs:varyings,outputs,code:code.join('\n')};
}

const declare=list=>list.map(v=>`var<private> ${v.name}:${v.type};\n`).join('');

async function generate() {
  const bundle=await build({stdin:{contents:`
    export {vertex,fragment,skyFragment,post,lightVS,lightFS} from './src/gl/shaders';
    export {bloomShader} from './src/gl/bloom';
    export {cableVertex,cableFragment} from './src/gl/wires';
    export {vertex as pointerVertex,fragment as pointerFragment} from './src/gl/pointer/shaders';
    export {combine} from './src/gl/composite';
    export {rippleShader} from './src/gl/ripples';
    export {orbit} from './src/gl/orbit';`,resolveDir:process.cwd()},
    bundle:true,write:false,format:'esm',platform:'neutral',external:['maplibre-gl','*/gpu'],logLevel:'error'});
  const glsl=await import('data:text/javascript;base64,'+Buffer.from(bundle.outputFiles[0].text).toString('base64'));
  let out='// Generated from src/gl by scripts/wgsl.mjs. Edit the GLSL and run it again.\n'+
    'export interface Shading {uniforms:Record<string,string>;code:string}\n';
  const add=(key,...sources)=>{
    const parts=sources.map(convert),seen=new Map();
    const uniforms=parts.flatMap(p=>p.uniforms).filter(u=>!seen.has(u.name)&&seen.set(u.name,1));
    // A vertex output has the same name as the matching fragment input.
    const variables=parts.flatMap(p=>[...p.inputs,...p.outputs]).filter(v=>!seen.has(v.name)&&seen.set(v.name,1));
    const code=declare([...uniforms,...variables])+parts.map((p,i)=>
      p.code.replace('fn main()',parts.length>1?`fn ${['vertex','fragment'][i]}_main()`:'fn fragment_main()')).join('\n');
    out+=`\nexport const ${key}:Shading={uniforms:${JSON.stringify(Object.fromEntries(uniforms.map(u=>[u.name,u.type])))},code:\`\n${code}\`};\n`;
  };
  add('surface',glsl.vertex,glsl.fragment);
  add('sky',glsl.skyFragment);
  add('present',glsl.post);
  add('lamps',glsl.lightVS,glsl.lightFS);
  add('bloom',glsl.bloomShader);
  add('cables',glsl.cableVertex,glsl.cableFragment);
  add('pointer',glsl.pointerVertex,glsl.pointerFragment);
  add('combine',glsl.combine);
  add('ripple',glsl.rippleShader);
  add('orbit',glsl.orbit);
  return out;
}

if(import.meta.url===pathToFileURL(process.argv[1]||'').href){
  const file='src/gpu/shading.ts',next=await generate();
  if(!process.argv.includes('--check'))await writeFile(file,next);
  else if(await readFile(file,'utf8').catch(()=>'')!==next){
    console.error(file+' is out of date. Run node scripts/wgsl.mjs.');process.exitCode=1;
  }
}
