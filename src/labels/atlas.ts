// Each row is a separate canvas so adding a name only changes a small
// source bitmap. A row at 2x resolution uses 256 KiB of pixels.
const width=1024,height=64;
interface Row {ctx:CanvasRenderingContext2D; left:number; names:string[]}
interface Print {image:HTMLCanvasElement; x:number; w:number}

export class LabelAtlas {
  /** Rows to fill before the oldest is reused. */
  limit=8;
  private rows:Row[]=[];
  private cursor=0;
  private prints=new Map<string,Print>();

  clear(){
    if(!this.rows.length)return;
    for(const row of this.rows)row.ctx.canvas.width=0;
    this.rows.length=0;this.cursor=0;this.prints.clear();
  }

  has(key:string){return this.prints.has(key);}

  /** Use the original text painter for oversized labels or if a device
   * cannot allocate another surface. All coordinates here are pixels. */
  draw(target:CanvasRenderingContext2D,key:string,advance:number,paint:(ctx:CanvasRenderingContext2D)=>void) {
    let print=this.prints.get(key);
    if(!print){
      const w=Math.ceil(advance+12)*2;
      if(!Number.isFinite(w)||w>width)return false;
      let row=this.rows[this.cursor];
      if(row&&row.left+w>width){
        this.cursor=(this.cursor+1)%this.limit;
        row=this.rows[this.cursor];
        if(row){
          for(const name of row.names)this.prints.delete(name);
          row.ctx.resetTransform();row.ctx.clearRect(0,0,width,height);
          row.names.length=0;row.left=0;
        }
      }
      if(!row){
        const image=target.canvas.ownerDocument.createElement('canvas');
        image.width=width;image.height=height;
        const ctx=image.getContext('2d');
        if(!ctx)return false;
        ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';
        row=this.rows[this.cursor]={ctx,left:0,names:[]};
      }
      const x=row.left;
      row.ctx.setTransform(2,0,0,2,x+w/2,height/2);
      paint(row.ctx);
      row.names.push(key);row.left+=w;
      print={image:row.ctx.canvas,x,w};
      this.prints.set(key,print);
    }
    const {image,x,w}=print;
    target.drawImage(image,x,0,w,height,-w/4,-height/4,w/2,height/2);
    return true;
  }
}
