import type {Map as Host} from 'maplibre-gl';

/** Small coloured POI roundels. A single tiny sprite page is enough and
 * no remote fonts or sprite servers are required. */
const signs:Record<string,[string,string]>={
  arts:['#9867d2','M3 9L12 4L21 9Z M4 19H20 M6 12V17 M10 12V17 M14 12V17 M18 12V17'],
  tree:['#3da674','M12 3L6 10H9L4 16H20L15 10H18Z M12 16V20'],
  rail:['#4c89d4','M6 13V6Q6 4 8 4H16Q18 4 18 6V13Q18 16 16 16H8Q6 16 6 13ZM7 11H17 M7 20L10 16 M17 20L14 16'],
  food:['#eb8a49','M5 5V11H11V5 M8 5V19 M18 5Q15 7 15 13H18 M18 5V19'],
  care:['#dc626c','M10 4H14V10H20V14H14V20H10V14H4V10H10Z'],
  field:['#319998','M12 4A8 8 0 1 0 12 20A8 8 0 1 0 12 4 M5 8L19 16 M6 17Q17 16 17 6'],
  star:['#ce6386','M12 3L14.6 8.6L21 9.5L16.2 14L17.4 20L12 17L6.6 20L7.8 14L3 9.5L9.4 8.6Z']
};
export function addSigns(map:Host){
  const canvas=document.createElement('canvas');
  canvas.width=canvas.height=48;
  const ctx=canvas.getContext('2d')!;
  ctx.scale(2,2);ctx.lineCap='round';ctx.lineJoin='round';
  for(const [name,[tint,path]] of Object.entries(signs)){
    if(map.hasImage('bk-'+name))continue;
    ctx.clearRect(0,0,24,24);
    ctx.lineWidth=1.5;
    ctx.strokeStyle='#ffffffed';ctx.fillStyle=tint;
    ctx.beginPath();ctx.arc(12,12,11,0,2*Math.PI);ctx.fill();ctx.stroke();
    ctx.save();ctx.translate(12,12);ctx.scale(.8,.8);ctx.translate(-12,-12);
    ctx.lineWidth=2.1;ctx.strokeStyle=ctx.fillStyle='white';
    const shape=new Path2D(path);
    if(name==='star'||name==='care')ctx.fill(shape);
    else ctx.stroke(shape);
    ctx.restore();
    map.addImage('bk-'+name,ctx.getImageData(0,0,48,48),{pixelRatio:2});
  }
}
