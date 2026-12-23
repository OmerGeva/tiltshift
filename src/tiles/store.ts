/** A published release holds only the files that changed. Its city.json says
 * which earlier release has each of the others. */
export interface Store {
  /** City folders relative to the one with this manifest. The first is the
   * default for every file that `files` leaves out. */
  folders:string[];
  files?:Record<string,number>;
}

/** The address of a file that city.json leads to. A folder without a store,
 * such as a local `tiles` directory, has all of its files in one place. */
export function tileURL({store}:{store?:Store},root:string,file:string):string {
  if(!store)return root+file;
  const folder=store.folders[store.files?.[file]??0];
  if(folder===undefined)throw Error('Invalid tile release');
  return new URL(folder+file,new URL(root,globalThis.document?.baseURI)).href;
}
