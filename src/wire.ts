// Inverse of compiler/wire.py. Only the worker expands this transport.
// The mesh builder sees one canonical command stream for both versions.
const OPS=0, EXTRA=1, META=2, COUNTS=3, HEIGHT=4, REF=5, DX=6, DY=7, LONG=8;
const strides=[1,1,8,2,2,1,1,1,1];
const header=13+4*strides.length;

export function unpackTile(input:ArrayBuffer):ArrayBuffer {
  const src=new DataView(input);
  const magic=src.getUint32(0);
  if(magic!==0x424b3032 && magic!==0x42503032)return input;
  const size=src.getUint32(9,true);
  if(size<9 || size>16*1024*1024 || size>input.byteLength*4)throw Error('Invalid tile size');
  const next:number[]=[],rows:number[]=[],end:number[]=[];
  let p=header;
  for(let i=0;i<strides.length;i++){
    const stop=src.getUint32(13+4*i,true);
    if(stop<p || stop>input.byteLength || (stop-p)%strides[i])throw Error('Invalid tile column');
    next.push(p);
    rows.push((stop-p)/strides[i]);
    end.push(p+rows[i]);
    p=stop;
  }
  if(p!==input.byteLength)throw Error('Unexpected tile tail');

  const bytes=new Uint8Array(input),out=new Uint8Array(size),dst=new DataView(out.buffer);
  out.set(bytes.subarray(0,9));
  out[3]=49; // BK01 or BP01
  let pos=9,opcode=0,cx=0,cy=0,unique=0;

  function move(col:number,n:number){
    const i=next[col];
    if(i+n>end[col])throw Error('Tile column overflow');
    if(n<=9)for(let j=0;j<n;j++)out[pos+j]=bytes[i+j];
    else out.set(bytes.subarray(i,i+n),pos);
    pos+=n;next[col]+=n;
  }
  function word(col:number){
    const i=next[col]++;
    if(i>=end[col])throw Error('Missing tile value');
    const v=bytes[i]+256*bytes[i+rows[col]];
    dst.setUint16(pos,v,true);
    pos+=2;
    return v;
  }
  function step(col:number){
    const i=next[col]++;
    if(i>=end[col])throw Error('Incomplete point');
    const value=src.getInt8(i);
    if(value!==-128)return value;
    const k=next[LONG];next[LONG]+=2;
    return src.getInt16(k,true);
  }
  // Only the previous 255 insertions in this building are addressable.
  // Keep their output offsets so the corner itself need not be copied.
  const history=new Uint32Array(256);
  function ring(slope=false){
    const n=word(COUNTS);
    const building=opcode===3;
    const shift=building && bytes[4]===1?1:0;
    let x=cx & ~shift,y=cy & ~shift;
    for(let j=0;j<n;j++){
      const ref=building?bytes[next[REF]++]:0;
      if(ref){
        if(ref>unique)throw Error('Invalid corner index');
        const i=history[(unique-ref)&255];
        x=dst.getInt16(i,true);y=dst.getInt16(i+2,true);
      }else{
        x+=step(DX)<<shift;
        y+=step(DY)<<shift;
        if(building)history[unique++&255]=pos;
      }
      dst.setInt16(pos,x,true);dst.setInt16(pos+2,y,true);pos+=4;
      if(slope)word(HEIGHT);
    }
  }
  function outline(slope=false){
    const n=word(COUNTS);
    for(let i=0;i<n;i++)ring(slope);
  }
  while(pos<size){
    move(OPS,2);
    opcode=out[pos-2];
    cx=cy=0;
    switch(opcode){
      case 1:case 6: outline(); break;
      case 2:case 9:{
        move(EXTRA,3);
        const slope=opcode===9 && !!(out[pos-1]&32);
        if(opcode===9)move(EXTRA,4);
        ring(slope);
        break;
      }
      case 3:{
        const i=next[META]++;
        if(i>=end[META])throw Error('Missing building');
        for(let k=0;k<8;k++)out[pos++]=bytes[i+k*rows[META]];
        cx=dst.getInt16(pos-4,true);cy=dst.getInt16(pos-2,true);
        unique=0;
        const n=word(COUNTS);
        for(let j=0;j<n;j++)outline(word(HEIGHT)===0);
        break;
      }
      case 4:move(EXTRA,7);break;
      case 5:move(EXTRA,7);move(EXTRA,out[pos-1]);break;
      case 7:move(EXTRA,14);break;
      case 8:move(EXTRA,word(COUNTS)*3);break;
      default:throw Error('Invalid tile opcode');
    }
  }
  if(pos!==size || next.some((i,k)=>i!==end[k]))throw Error('Inconsistent tile dimensions');
  return out.buffer;
}
