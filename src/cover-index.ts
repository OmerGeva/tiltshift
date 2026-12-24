/** What a land cover server holds. The browser and hosting/cover share this. */
export interface Index {
  version:number;
  tileSize:number;
  minzoom:number;
  maxzoom:number;
  /** Version 1 lists every tile. */
  rows?:Record<number,Record<number,number[]>>;
  /** Version 2 lists the 3 degree source files, from 84 north and 180 west,
   * one hex digit for four columns. This stays near 2 KB for the world. */
  grid?:{rows:string[]};
}
type Tile={z:number;x:number;y:number};

/** Do not request empty ocean, other countries in a US set, or holes such
 * as a transparent tile over a reservoir. */
export function hasCover(index:Pick<Index,'rows'|'grid'>,tile:Tile){
  if(index.grid)return onGrid(index.grid.rows,tile);
  // Row entries are inclusive [west,east] pairs.
  const spans=index.rows?.[tile.z]?.[tile.y];
  if(spans)for(let i=0;i<spans.length;i+=2){
    if(tile.x<spans[i])return false;
    if(tile.x<=spans[i+1])return true;
  }
  return false;
}

function onGrid(rows:string[],{z,x,y}:Tile){
  const n=2**z;
  if(x<0||y<0||x>=n||y>=n)return false;
  const south=(j:number)=>(84-Math.atan(Math.sinh(Math.PI*(1-2*j/n)))*180/Math.PI)/3;
  // A shared edge does not reach into the next file.
  const last=(v:number)=>Math.ceil(v)-1;
  for(let r=Math.max(0,Math.floor(south(y)));r<=Math.min(rows.length-1,last(south(y+1)));r++)
    for(let c=Math.floor(x*120/n);c<=last((x+1)*120/n);c++)
      if(parseInt(rows[r][c>>2],16)>>(3-(c&3))&1)return true;
  return false;
}
