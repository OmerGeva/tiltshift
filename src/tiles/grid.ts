// The same local metre grid is used in the compiler, worker and renderer.
export const SIZES = [8192,2048,1024,512] as const;
export const PAGE = SIZES[3];
export const SIDE = SIZES[0]/PAGE;

/** Four bits per axis identify the page within an 8 km parent. The
 * anchor owns the entire building, including projecting bay windows. */
export function pageId(x:number,y:number) {
  return (Math.floor(x/PAGE)&15) | ((Math.floor(y/PAGE)&15)<<4);
}
