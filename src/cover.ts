import type {Region} from './catalog';

// Separate from the city catalog. A new landmark never republishes this layer.
const hosted='https://tiles.tiltshiftmaps.com/cover/us-2021-v200/20261223-2/';

export function coverRoot(option?:boolean|string){
  if(!option)return;
  const url=new URL(option===true?hosted:option,document.baseURI);
  if(!['https:','http:'].includes(url.protocol))throw Error('Use an HTTP(S) directory for landCover');
  url.pathname=url.pathname.replace(/\/?$/,'/');
  url.hash=url.search='';
  return url.href;
}

export function coverCredit(root:string){
  const link=document.createElement('a');
  link.href=root+'credits.txt';
  link.textContent='© ESA WorldCover 2021';
  link.target='_blank';
  link.rel='noopener noreferrer';
  return link.outerHTML;
}

type Asset={file:string;width:number;height:number};
type Grid=Pick<Region,'bounds'|'scale'|'origin'>&{full:Asset;small:Asset};
type Layout=Pick<Grid,'bounds'|'scale'|'origin'>;
export function matches(region:Layout,grid:Layout){
  return (['bounds','scale','origin'] as const).every(k=>
    region[k].length===grid[k].length&&region[k].every((n,i)=>n===grid[k][i]));
}

async function read(url:string,signal:AbortSignal){
  const res=await fetch(url,{signal,credentials:'omit'});
  if(!res.ok)throw Error('Land cover returned HTTP '+res.status);
  return res;
}

/** Fetch one small north-up image in the active survey's exact projection.
 * No geographic fallback by city name when a developer changes the bounds. */
export async function cityCover(root:string,region:Region,compact:boolean,signal:AbortSignal){
  const grids:Record<string,Grid>=await (await read(root+'cities.json',signal)).json();
  const grid=grids[region.id];
  if(!grid||!matches(region,grid))return;
  const {width,height,file}=compact?grid.small:grid.full;
  if(!/^cities\/[a-z0-9-]+\.png$/.test(file)||width<1||height<1||Math.max(width,height)>3072)
    throw Error('Invalid land cover grid');
  const blob=await (await read(root+file,signal)).blob();
  const image=await createImageBitmap(blob,{premultiplyAlpha:'premultiply',colorSpaceConversion:'none'});
  if(signal.aborted||image.width!==width||image.height!==height){
    image.close();
    if(!signal.aborted)throw Error('Unexpected land cover dimensions');
    return;
  }
  return image;
}

interface Index {
  version:number;
  tileSize:number;
  minzoom:number;
  maxzoom:number;
  rows:Record<number,Record<number,number[]>>;
}
export async function coverIndex(root:string,signal:AbortSignal):Promise<Index>{
  const index:Index=await (await read(root+'index.json',signal)).json();
  if(index.version!==1||index.tileSize!==1024||index.minzoom!==4||index.maxzoom!==12||!index.rows)
    throw Error('Invalid land cover index');
  return index;
}

/** Row entries are inclusive [west,east] pairs. Do not request empty ocean,
 * other countries, or holes such as a transparent tile over a reservoir. */
export function hasCover(index:Index,{z,x,y}:{z:number;x:number;y:number}){
  const spans=index.rows[z]?.[y];
  if(spans)for(let i=0;i<spans.length;i+=2){
    if(x<spans[i])return false;
    if(x<=spans[i+1])return true;
  }
  return false;
}
