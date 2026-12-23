import {behind} from '../anchors';
import {clamp,toLocal,type Camera} from '../camera';
import {rgb} from '../gl/color';
import type {Batch} from '../gl/scene';
import type {LngLat} from '../types';
import {landmarkBuilding,type BuildingPaint,type BuildingTarget,type Highlight} from './buildings';
import {range,type Overlay} from './ground';

export type PopoverTarget=BuildingTarget|LngLat;
export interface PopoverOptions {
  /** Plain text. Defaults to the landmark name or "Building". */
  title?:string;
  /** Plain text. Defaults to the approximate building height. */
  description?:string;
  /** An optional live DOM node below the text. No HTML strings are parsed. */
  content?:HTMLElement;
  /** Accent and temporary building tint. Default #ff6038. */
  color?:string;
  /** Tint the building until the popover closes. Default true. */
  highlight?:boolean;
  /** Metres above local ground. Defaults to the roof or 0 for a coordinate. */
  altitude?:number;
  /** Hide the card when another building obscures its anchor. Default false. */
  occlude?:boolean;
}
export interface Popover extends Overlay<PopoverOptions> {
  /** The card, including the close button. */
  readonly element:HTMLElement;
}

function element(css:string){
  const el=document.createElement('div');
  el.style.cssText=css;
  return el;
}
function check(options:PopoverOptions){
  rgb(options.color??'#ff6038');
  if(options.altitude!==undefined&&!Number.isFinite(options.altitude))throw RangeError('Expected a finite altitude');
  if(options.content!==undefined&&options.content.nodeType!==1)throw TypeError('Expected an element for popover content');
}

/** The pin is always at the projected 3D point. Only the card moves to stay
 * inside the map. The leader ends under the edge of the card. */
export class Card implements Popover {
  private root=element('position:absolute;top:0;left:0;z-index:1;pointer-events:none;visibility:hidden');
  private line=element('position:absolute;top:-1px;left:0;height:2px;background:white;transform-origin:left;box-shadow:0 1px 4px #12243950');
  private pin=element('position:absolute;top:-7px;left:-7px;box-sizing:border-box;width:14px;height:14px;border-radius:50%;background:var(--ink);border:3px solid white;box-shadow:0 0 0 6px #ffffff38,0 2px 8px #081a3270');
  readonly element=element('position:absolute;pointer-events:auto;cursor:auto;box-sizing:border-box;width:max-content;overflow:auto;overflow-wrap:anywhere;overscroll-behavior:contain;padding:14px 43px 14px 16px;border:1px solid #ffffff52;border-radius:17px;font:13px/1.4 system-ui,sans-serif;text-align:left;backdrop-filter:blur(18px) saturate(1.35);box-shadow:0 2px 1px #12243928,0 8px 16px -5px #12243932,0 18px 44px -10px #09213945');
  private title=element('font-size:16px;font-weight:680;letter-spacing:-.025em;line-height:1.25');
  private detail=element('margin-top:4px;opacity:.76;font-variant-numeric:tabular-nums');
  private close=document.createElement('button');
  private size=new ResizeObserver(()=>this.repaint());
  private selection?:Highlight;
  private options:PopoverOptions={};
  private removed=false;
  private shown=false;
  private side=0;
  private name='';
  private height?:number;
  constructor(private parent:HTMLElement,private target:PopoverTarget,options:PopoverOptions,
    private buildings:BuildingPaint,private repaint:()=>void,private closed:()=>void){
    if(Array.isArray(target)){
      range(target[0],-180,180,'Longitude');range(target[1],-85.051129,85.051129,'Latitude');
    }
    this.root.className='tiltshift-popover';
    this.element.setAttribute('role','group');
    this.title.setAttribute('aria-live','polite');
    this.close.type='button';this.close.setAttribute('aria-label','Close popover');
    this.close.style.cssText='position:absolute;right:6px;top:6px;padding:0;background:transparent;border:0;cursor:pointer;color:inherit;opacity:.75;width:32px;height:32px;font:20px/32px system-ui,sans-serif;text-align:center;border-radius:50%';
    this.close.textContent='×';
    this.element.append(this.title,this.detail,this.close);
    this.root.append(this.line,this.pin,this.element);
    this.update(options);
    this.close.onclick=()=>this.remove();
    this.parent.append(this.root);
    this.parent.addEventListener('keydown',this.key);
    this.size.observe(this.element);
  }
  private key=(e:KeyboardEvent)=>{if(e.key==='Escape'&&!e.defaultPrevented)this.remove();};
  private text(){
    const title=this.options.title??(this.name||(Array.isArray(this.target)?'Location':'Building'));
    const detail=this.options.description??(this.height===undefined?'':Math.round(this.height)+' m tall');
    this.element.setAttribute('aria-label',title);
    this.title.textContent=title;this.detail.textContent=detail;
    this.detail.hidden=!detail;
  }
  update(patch:PopoverOptions){
    if(this.removed)return;
    const next={...this.options,...patch};
    check(next);
    const color=next.color??'#ff6038';
    this.root.style.setProperty('--ink',color);
    if(!Array.isArray(this.target)&&next.highlight!==false){
      if(!this.selection)this.selection=this.buildings.select(this.target,{color});
      else if(next.color!==this.options.color)this.selection.update({color});
    }else{this.selection?.remove();this.selection=undefined;}
    if(next.content!==this.options.content){
      this.options.content?.remove();
      if(next.content)this.element.append(next.content);
    }
    this.options=next;this.text();this.repaint();
  }
  remove(){
    if(this.removed)return;
    this.removed=true;
    if(this.element.contains(document.activeElement))this.parent.querySelector('canvas')?.focus({preventScroll:true});
    this.parent.removeEventListener('keydown',this.key);
    this.size.disconnect();this.close.onclick=null;
    this.root.remove();this.selection?.remove();this.closed();
  }
  private hide(){this.root.style.visibility='hidden';}
  draw(c:Camera|undefined,batches:Batch[],night:boolean){
    if(!c)return this.hide();
    const {target,options}=this;
    let ll:LngLat,z=0,name='',height:number|undefined;
    if(Array.isArray(target))ll=target;
    else{
      const m=typeof target==='string'?c.city.landmarks.find(m=>m.id===target):undefined;
      const b=typeof target==='string'?(m&&landmarkBuilding(c.city,m)):target;
      if(!b||b.city!==c.city.id)return this.hide();
      ll=b.center;z=height=b.height;name=b.name??'';
    }
    if(name!==this.name||height!==this.height){this.name=name;this.height=height;this.text();}
    const [x,y]=c.project(...toLocal(c.city,ll),options.altitude??z);
    if(!(x>=0&&y>=0&&x<c.width&&y<c.height)||
      (options.occlude&&behind(c,batches,ll,options.altitude??z)))return this.hide();
    const {style}=this.element;
    style.color=night?'#f6f8ff':'#112034';
    style.backgroundColor=night?'#152134ed':'#fffffff2';
    style.maxWidth=Math.max(1,Math.min(310,c.width-24))+'px';
    style.maxHeight=Math.max(1,c.height-24)+'px';
    const w=this.element.offsetWidth,h=this.element.offsetHeight;
    const right=c.width-x-w-12,left=x-w-12;
    // Hysteresis keeps the panel from flipping during a small orbit.
    if(!(this.side>0&&right>32||this.side<0&&left>32))
      this.side=Math.max(right,left)>64?(right>=left?1:-1):0;
    const gap=Math.min(116,Math.max(46,c.width*.12));
    const dx=this.side>0?Math.min(gap,right):this.side<0?-Math.min(gap,left):-w/2;
    const dy=this.side?-h-22:y>h+48?-h-36:36;
    const u=clamp(dx,12-x,c.width-12-w-x),v=clamp(dy,12-y,c.height-12-h-y);
    const a=clamp(0,u+15,u+w-15),b=clamp(0,v+15,v+h-15);
    this.line.style.width=Math.hypot(a,b)+'px';
    this.line.style.transform='rotate('+Math.atan2(b,a)+'rad)';
    style.left=u+'px';style.top=v+'px';
    this.root.style.transform='translate3d('+x+'px,'+y+'px,0)';
    this.root.style.visibility='visible';
    if(!this.shown&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
      this.element.animate([{opacity:0,transform:'perspective(460px) translateY(12px) rotateX(-12deg) scale(.93)'},
        {opacity:1,transform:'none'}],{duration:280,easing:'cubic-bezier(.15,.8,.25,1)'});
    }
    this.shown=true;
  }
}
