import http from 'node:http';
import {pathToFileURL} from 'node:url';
import {createReadStream} from 'node:fs';
import {stat} from 'node:fs/promises';
import {extname,resolve,sep} from 'node:path';
import {createGzip} from 'node:zlib';
const mime={'.html':'text/html; charset=utf-8','.js':'text/javascript','.mjs':'text/javascript','.geojson':'application/geo+json','.css':'text/css','.json':'application/json',
  '.svg':'image/svg+xml','.jpg':'image/jpeg','.webp':'image/webp','.png':'image/png','.mp4':'video/mp4',
  '.woff2':'font/woff2','.ico':'image/x-icon','.webm':'video/webm'};
const port=Number(process.env.PORT||4827),host=process.env.HOST||'127.0.0.1';
export function server({tiles=resolve('tiles'),overlay}={}) { return http.createServer(async (req,res)=>{
  try {
    const url=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
    const loose=/^\/(tiles|media)\//.test(url);
    const layer=url.startsWith('/tiles/');
    const base=layer?resolve(tiles):resolve(loose?'media':'dist');
    let file=resolve(base,'.'+(loose?url.slice(url.indexOf('/',1)):url));
    if(!file.startsWith(base+sep)&&file!==base)throw Error();
    if(overlay && layer){
      const candidate=resolve(overlay,'.'+url.slice(6));
      if(candidate.startsWith(resolve(overlay)+sep) && (await stat(candidate).catch(()=>null))?.isFile())file=candidate;
    }
    // Pages work without their extension, as on the public site.
    if(!layer&&!extname(file)&&!await stat(file).catch(()=>null))file+='.html';
    if((await stat(file)).isDirectory())file+='/index.html';
    const {size,ino,mtimeMs}=await stat(file);
    const ext=extname(file),etag='"'+ino+'-'+size+'-'+mtimeMs+'"';
    res.setHeader('Content-Type',mime[ext]||'application/octet-stream');
    res.setHeader('ETag',etag);
    // A recipe can change without changing the asset URL. Revalidate the
    // model and its manifest together, leaving the regional tile cache alone.
    const model=layer&&(ext==='.json'||ext==='.bkm');
    res.setHeader('Cache-Control',loose&&!overlay&&!model?'private, max-age=60':'no-cache');
    res.setHeader('Accept-Ranges','bytes');
    if(req.headers['if-none-match']===etag){res.writeHead(304).end();return;}
    const range=/^bytes=(\d+)-(\d*)$/.exec(req.headers.range||'');
    const start=range?+range[1]:0,end=range?.[2]?Math.min(+range[2],size-1):size-1;
    if (start>end){res.writeHead(416).end();return;}
    if(range){res.statusCode=206;res.setHeader('Content-Range',`bytes ${start}-${end}/${size}`);}
    const zip=!range && /gzip/.test(req.headers['accept-encoding']||'') && /\.(html|css|m?js|(?:geo)?json|svg)$/.test(file);
    if(zip){res.setHeader('Content-Encoding','gzip');res.setHeader('Vary','Accept-Encoding');}
    else res.setHeader('Content-Length',end-start+1);
    if(req.method==='HEAD'){res.end();return;}
    const source=createReadStream(file,{start,end});
    res.once('close',()=>source.destroy());source.on('error',()=>res.destroy());
    (zip?source.pipe(createGzip()):source).pipe(res);
  } catch {res.writeHead(404).end('Not found');}
});
}

export async function testServer() {
  const s=server();
  await new Promise((resolve,reject)=>s.once("error",reject).listen(0,'127.0.0.1',resolve));
  return {url:'http://127.0.0.1:'+s.address().port,close:()=>{s.close();s.closeAllConnections();}};
}
if(import.meta.url===pathToFileURL(process.argv[1]||'').href)
  server().listen(port,host,()=>console.log(`BoroughKit at http://${host}:${port}`));
