import type {Region} from './catalog';
import type {Index} from './cover-index';

export {hasCover} from './cover-index';

// Separate from the city catalog. A new landmark never republishes this layer.
const hosted='https://cover.tiltshiftmaps.com/';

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

/** The city tiles hold data under terms that ask for a visible credit, such as
 * CC BY 4.0 for Washington, DC. This page names every publisher and license. */
export const dataCredit='<a href="https://tiltshiftmaps.com/home/license/" target="_blank" rel="noopener noreferrer">Map data credits</a>';

type Asset={file:string;width:number;height:number;bytes?:number};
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

/** Land color at the best size that has arrived. Pass the width of the last
 * one to wait for a larger one, or for nothing if there is none. */
export type Cover=(than?:number)=>Promise<ImageBitmap|undefined>;

/** Start the download with the city manifest. The preview and host share
 * the bytes but each owns (and closes) its own decoded texture. In stages, a
 * large screen opens with the small image where that is less than half of the
 * transfer. The full one starts when a map first asks for more. */
export function cityCover(root:string,region:Region,compact:boolean,signal:AbortSignal,stages=false):Cover{
  const grid=cityGrid(root,region,signal);
  const staged=({small,full}:Grid)=>stages&&!compact&&2*(small.bytes??Infinity)<(full.bytes??0);
  const get=async(pick:(grid:Grid)=>Asset|undefined)=>{
    try{
      const found=await grid,asset=found&&pick(found);
      return asset&&await cityImage(root,asset,signal);
    }catch(error){if(!signal.aborted)console.warn('Land cover unavailable',error);}
  };
  const first=get(grid=>compact||staged(grid)?grid.small:grid.full);
  let full:ReturnType<typeof get>|undefined,sharp:Awaited<ReturnType<typeof get>>;
  return async than=>{
    const more=than!==undefined;
    const data=more?await (full??=get(grid=>staged(grid)?grid.full:undefined).then(image=>sharp=image)):sharp??await first;
    if(!data||signal.aborted)return;
    const {blob,width,height}=data;
    const image=await createImageBitmap(blob,{premultiplyAlpha:'premultiply',colorSpaceConversion:'none'});
    if(image.width===width&&image.height===height)return image;
    image.close();
    throw Error('Unexpected land cover dimensions');
  };
}

async function cityGrid(root:string,region:Region,signal:AbortSignal){
  const grids:Record<string,Grid>=await (await read(root+'cities.json',signal)).json();
  const grid=grids[region.id];
  return grid&&matches(region,grid)?grid:undefined;
}

async function cityImage(root:string,{width,height,file}:Asset,signal:AbortSignal){
  if(!/^cities\/[a-z0-9-]+\.png$/.test(file)||width<1||height<1||Math.max(width,height)>3072)
    throw Error('Invalid land cover grid');
  const blob=await (await read(root+file,signal)).blob();
  return {blob,width,height};
}

export async function coverIndex(root:string,signal:AbortSignal):Promise<Index>{
  const index:Index=await (await read(root+'index.json',signal)).json();
  if(index.tileSize!==1024||index.minzoom!==4||index.maxzoom!==12||!(index.version===1&&index.rows||index.version===2&&index.grid))
    throw Error('Invalid land cover index');
  return index;
}
