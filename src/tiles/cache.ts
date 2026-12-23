/** A compact second tier. After a reversal the decoder can reconstruct a
 * block from these bytes without retaining megabytes of expanded WebGL
 * data. Scoped to one city version, never persisted across SDK sessions. */
export class CompressedCache {
  private entries=new Map<string,ArrayBuffer>();
  bytes=0;
  hits=0;
  constructor(public limit:number){}
  has(key:string){return this.entries.has(key);}

  remember(key:string,data:ArrayBuffer){
    const size=data.byteLength;
    if(!size||size>this.limit)return;
    const last=this.entries.get(key);
    if(last){this.bytes-=last.byteLength;this.entries.delete(key);}
    this.entries.set(key,data.slice(0));
    this.bytes+=size;
    if(this.bytes<=this.limit)return;
    for(const [id,item] of this.entries){
      this.entries.delete(id);
      this.bytes-=item.byteLength;
      if(this.bytes<=this.limit)break;
    }
  }
  forget(key:string){
    this.bytes-=this.entries.get(key)?.byteLength??0;
    this.entries.delete(key);
  }
  copy(key:string){
    const data=this.entries.get(key);
    if(!data)return;
    this.hits++;
    this.entries.delete(key);this.entries.set(key,data);
    return data.slice(0);
  }
  clear(){this.entries.clear();this.bytes=0;}
}
