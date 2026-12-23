/** A published release holds only the files that changed. Its city.json says
 * which earlier release has each of the others. */
export interface Store {
  /** City folders relative to the one with this manifest. The first is the
   * default for every file that `files` leaves out. */
  folders:string[];
  files?:Record<string,number>;
  /** Folders with smaller copies of the tiles, in the order of `folders`.
   * Only a WebAssembly decoder that knows the format can read those. */
  packed?:{format:number;folders:string[]};
}
/** The one that wasm/ reads. The same number is in scripts/pack.mjs. */
const FORMAT=1;

/** The address of a file that city.json leads to. A folder without a store,
 * such as a local `tiles` directory, has all of its files in one place. */
export function tileURL({store}:{store?:Store},root:string,file:string):string {
  if(!store)return root+file;
  const folder=store.folders[store.files?.[file]??0];
  if(folder===undefined)throw Error('Invalid tile release');
  return resolve(folder+file,root);
}
/** The smaller copy of a tile, if this release has one. */
export function packedURL({store}:{store?:Store},root:string,file:string):string|undefined {
  const folder=store?.packed?.format===FORMAT?store.packed.folders[store.files?.[file]??0]:undefined;
  return folder?resolve(folder+file,root):undefined;
}
const resolve=(path:string,root:string)=>new URL(path,new URL(root,globalThis.document?.baseURI)).href;
