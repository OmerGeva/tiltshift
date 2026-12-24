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

  // Coalesce precision trackpad input, then ease to where it points. The
  // shared id makes a whole swipe one movement. A jump would end a movement
  // on every frame, and pages do real work then, such as updating a link.
  let frame=0,bearing=0,pitch=0,aim:{bearing:number;pitch:number}|undefined;
  map.on('moveend',()=>{aim=undefined;});
  function turn(dx:number,dy:number,originalEvent:Event){
    bearing+=dx;
    if(options.pitchWithRotate!==false)pitch+=dy;
    if(frame)return;
    frame=requestAnimationFrame(()=>{
      frame=0;
      const from=aim??{bearing:map.getBearing(),pitch:map.getPitch()};
      const to={bearing:from.bearing+bearing,
        pitch:Math.min(map.getMaxPitch(),Math.max(map.getMinPitch(),from.pitch+pitch))};
      const moved=bearing||pitch;
      bearing=pitch=0;
      if(!moved||!map.dragRotate.isEnabled())return;
      map.easeTo({...to,duration:120,easing:t=>1-(1-t)**3,easeId:'trackpad',essential:true},{originalEvent});
      // Starting may end another movement, which clears the old aim.
      aim=to;
    });
  }
  // Lock the axis for a scroll burst so diagonal noise cannot also zoom.
  // Take a turn before the host sees it, since the host stops the camera for
  // every wheel event that a map listener cancels.
  let last=-Infinity,horizontal=false;
  map.getCanvasContainer().addEventListener('wheel',e=>{
    if(e.defaultPrevented||e.ctrlKey||e.deltaMode!==0||!map.dragRotate.isEnabled())return;
    // An embedded map leaves swipes to the page and Command-scroll to zoom.
    if(map.cooperativeGestures.isEnabled())return;
    if(e.timeStamp-last>160)horizontal=Math.abs(e.deltaX)>Math.abs(e.deltaY);
    last=e.timeStamp;
    if(!horizontal&&!e.metaKey)return;
    e.preventDefault();e.stopImmediatePropagation();
    turn(e.deltaX*.3,e.metaKey?-e.deltaY*.25:0,e);
  },{signal,capture:true,passive:false});

  // Desktop Safari exposes two-finger twists as cumulative angles.
  // Leave touchscreens to MapLibre's own pinch/rotate handler.
  if(!navigator.maxTouchPoints){
    let angle=0,kind:'twist'|'pinch'|undefined;
    canvas.addEventListener('gesturestart',()=>{angle=0;kind=undefined;},{signal});
    canvas.addEventListener('gesturechange',e=>{
      const {rotation,scale=1}=e as Event&{rotation:number;scale?:number};
      if(!Number.isFinite(rotation)||!map.dragRotate.isEnabled())return;
      // Fingers always wobble. The first clear motion decides, so a pinch
      // keeps zooming and a twist does not fight it for the camera.
      if(!kind){
        if(Math.abs(Math.log2(scale))>.08)kind='pinch';
        else if(Math.abs(rotation)>4){kind='twist';angle=rotation;}
      }
      if(kind!=='twist')return;
      e.preventDefault();
      const delta=rotation-angle;
      angle=rotation;
      if(delta)turn(-delta,0,e);
    },{signal,passive:false});
  }
  map.once('remove',()=>{events.abort();cancelAnimationFrame(frame);});
}
