import http from 'node:http';
import {pathToFileURL} from 'node:url';
import {randomUUID} from 'node:crypto';
import {createReadStream} from 'node:fs';
import {mkdir,readFile,rename,rm,stat,writeFile} from 'node:fs/promises';
import {basename,dirname,extname,join,resolve,sep} from 'node:path';
import {createGzip} from 'node:zlib';
import {readPinned,release} from './tiles.mjs';
import {tiled} from './pack.mjs';
import {brotli,encodings} from './delivery.mjs';
const mime={'.html':'text/html; charset=utf-8','.js':'text/javascript','.mjs':'text/javascript','.geojson':'application/geo+json','.css':'text/css','.json':'application/json',
  '.svg':'image/svg+xml','.jpg':'image/jpeg','.webp':'image/webp','.png':'image/png','.mp4':'video/mp4',
  '.woff2':'font/woff2','.ico':'image/x-icon','.webm':'video/webm'};
const port=Number(process.env.PORT||4827),host=process.env.HOST||'127.0.0.1';
/** Address search as on the public site, with the key from the environment or
 * from .env.local. Without a key the page only finds landmarks. */
async function suggest(req,res){
  try{process.loadEnvFile('.env.local')}catch{/* Optional */}
  const {search}=await import('../hosting/addresses.js');
  const {cities}=JSON.parse(await readFile('tiles/catalog.json','utf8'));
  const answer=await search(new Request(new URL(req.url,'http://localhost'),{method:req.method,headers:{'sec-fetch-site':req.headers['sec-fetch-site']??''}}),process.env,undefined,cities);
  res.writeHead(answer.status,Object.fromEntries(answer.headers)).end(Buffer.from(await answer.arrayBuffer()));
}
export function server({tiles=resolve('tiles'),overlay,site=process.env.TILTSHIFT_REVIEW_SITE||'dist'}={}) {
  const review=site===process.env.TILTSHIFT_REVIEW_SITE;
  const pending=new Map();
  let pinned;
  async function fetchBlock(name,file){
    pinned??=release();
    const bytes=await readPinned(await pinned,name);
    await mkdir(dirname(file),{recursive:true});
    const part=join(dirname(file),'.'+basename(file)+'.'+randomUUID()+'.part');
    try{await writeFile(part,bytes);await rename(part,file)}
    finally{await rm(part,{force:true})}
  }
  return http.createServer(async (req,res)=>{
  try {
    const url=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
    if(url==='/search'){await suggest(req,res);return;}
    const loose=/^\/(tiles|media)\//.test(url);
    const layer=url.startsWith('/tiles/');
    const base=layer?resolve(tiles):resolve(loose?'media':site);
    let file=resolve(base,'.'+(loose?url.slice(url.indexOf('/',1)):url));
    if(!file.startsWith(base+sep)&&file!==base)throw Error();
    if(overlay && layer){
      const candidate=resolve(overlay,'.'+url.slice(6));
      if(candidate.startsWith(resolve(overlay)+sep) && (await stat(candidate).catch(()=>null))?.isFile())file=candidate;
    }
    // A render needs only the survey blocks the camera actually selects.
    const name=url.slice('/tiles/'.length);
    if(review&&layer&&base===resolve('tiles')&&tiled(name)&&!await stat(file).catch(()=>null)){
      if(!pending.has(name))pending.set(name,fetchBlock(name,file).finally(()=>pending.delete(name)));
      await pending.get(name);
    }
    // Generated SDK modules come from the review build. Serve the gallery
    // and its current records directly so each new model needs no site rebuild.
    if(review&&!loose&&!await stat(file).catch(()=>null)){
      const source=resolve('site','.'+url);
      if(!source.startsWith(resolve('site')+sep))throw Error();
      file=source;
    }
    if(review&&url==='/')file=resolve('site/home/index.html');
    // Pages work without their extension, as on the public site.
    if(!layer&&!extname(file)&&!await stat(file).catch(()=>null))file+='.html';
    if((await stat(file)).isDirectory())file+='/index.html';
    const {size,ino,mtimeMs}=await stat(file);
    const ext=extname(file);
    const range=/^bytes=(\d+)-(\d*)$/.exec(req.headers.range||'');
    const text=/\.(html|css|m?js|(?:geo)?json|svg)$/.test(file);
    const accept=encodings(req.headers['accept-encoding']);
    const packed=text&&!range&&accept.br?await brotli(file,size):undefined;
    const encoding=packed?'br':text&&!range&&accept.gzip?'gzip':'';
    const etag='"'+ino+'-'+size+'-'+mtimeMs+'-'+encoding+'"';
    if(text)res.setHeader('Vary','Accept-Encoding');
    res.setHeader('Content-Type',mime[ext]||'application/octet-stream');
    res.setHeader('ETag',etag);
    // A recipe can change without changing the asset URL. Revalidate the
    // model and its manifest together, leaving the regional tile cache alone.
    const model=layer&&(ext==='.json'||ext==='.bkm');
    const hashed=/^\/start\/[a-f0-9]{20}\.bkh$/.test(url);
    res.setHeader('Cache-Control',hashed?'private, max-age=31536000, immutable':
      loose&&!overlay&&!model?'private, max-age=60':'no-cache');
    res.setHeader('Accept-Ranges','bytes');
    if(req.headers['if-none-match']===etag){res.writeHead(304).end();return;}
    const start=range?+range[1]:0,end=range?.[2]?Math.min(+range[2],size-1):size-1;
    if (start>end){res.writeHead(416).end();return;}
    if(range){res.statusCode=206;res.setHeader('Content-Range',`bytes ${start}-${end}/${size}`);}
    if(encoding)res.setHeader('Content-Encoding',encoding);
    if(encoding!=='gzip')res.setHeader('Content-Length',packed?.length??end-start+1);
    if(req.method==='HEAD'){res.end();return;}
    if(packed){res.end(packed);return;}
    const source=createReadStream(file,{start,end});
    res.once('close',()=>source.destroy());source.on('error',()=>res.destroy());
    (encoding==='gzip'?source.pipe(createGzip()):source).pipe(res);
  } catch {res.writeHead(404).end('Not found');}
});
}

export async function testServer() {
  const s=server();
  await new Promise((resolve,reject)=>s.once("error",reject).listen(0,'127.0.0.1',resolve));
  return {url:'http://127.0.0.1:'+s.address().port,close:()=>{s.close();s.closeAllConnections();}};
}
if(import.meta.url===pathToFileURL(process.argv[1]||'').href)
  server().listen(port,host,()=>console.log(`Tiltshift at http://${host}:${port}`));
