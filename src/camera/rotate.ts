import type {Map as Host,MapOptions} from 'maplibre-gl';

/** Use the host's drag handlers for Command-drag too. They choose the
 * gesture on mousedown, then track the button until release, even off-map. */
export function bindRotation(map:Host,options:MapOptions){
  if(options.interactive===false||options.dragRotate===false)return;
  const canvas=map.getCanvas(),events=new AbortController(),{signal}=events;
  canvas.addEventListener('mousedown',e=>{
    if(e.button!==0||!e.metaKey||e.ctrlKey||e.shiftKey||!map.dragRotate.isEnabled())return;
    e.stopPropagation();
    e.preventDefault();
    canvas.dispatchEvent(new MouseEvent('mousedown',{
      bubbles:true,cancelable:true,view:e.view,button:e.button,buttons:e.buttons,
      clientX:e.clientX,clientY:e.clientY,screenX:e.screenX,screenY:e.screenY,
      ctrlKey:true,metaKey:true,altKey:e.altKey,detail:e.detail
    }));
  },{signal});

  // Coalesce precision trackpad input before asking the host to update.
  let frame=0,bearing=0,pitch=0;
  function turn(dx:number,dy:number,originalEvent:Event){
    bearing+=dx;
    if(options.pitchWithRotate!==false)pitch+=dy;
    if(frame)return;
    frame=requestAnimationFrame(()=>{
      frame=0;
      if(map.dragRotate.isEnabled()&&(bearing||pitch))
        map.jumpTo({bearing:map.getBearing()+bearing,pitch:map.getPitch()+pitch},{originalEvent});
      bearing=pitch=0;
    });
  }
  // Lock the axis for a scroll burst so diagonal noise cannot also zoom.
  let last=-Infinity,horizontal=false;
  map.on('wheel',event=>{
    const e=event.originalEvent;
    if(event.defaultPrevented||e.ctrlKey||e.deltaMode!==0||!map.dragRotate.isEnabled())return;
    // An embedded map leaves swipes to the page and Command-scroll to zoom.
    if(map.cooperativeGestures.isEnabled())return;
    if(e.timeStamp-last>160)horizontal=Math.abs(e.deltaX)>Math.abs(e.deltaY);
    last=e.timeStamp;
    if(!horizontal&&!e.metaKey)return;
    event.preventDefault();e.preventDefault();
    turn(e.deltaX*.3,e.metaKey?-e.deltaY*.25:0,e);
  });

  // Desktop Safari exposes two-finger twists as cumulative angles.
  // Leave touchscreens to MapLibre's own pinch/rotate handler.
  if(!navigator.maxTouchPoints){
    let angle=0;
    canvas.addEventListener('gesturestart',()=>{angle=0;},{signal});
    canvas.addEventListener('gesturechange',e=>{
      const rotation=(e as Event&{rotation:number}).rotation;
      if(!Number.isFinite(rotation)||!map.dragRotate.isEnabled())return;
      const delta=rotation-angle;
      angle=rotation;
      if(delta){e.preventDefault();turn(-delta,0,e);}
    },{signal,passive:false});
  }
  map.once('remove',()=>{events.abort();cancelAnimationFrame(frame);});
}
