import type {Caption} from './policy';

// Tile coordinates run from metre precision to sixteenths of a metre.
// Preserve the exact anchor, including the text direction, while another
// representation of the same feature takes over. Never keep an absent
// feature alive or snap a label to the next occurrence of its name.
export class LabelHistory {
  private byName=new Map<string,Caption[]>();
  private keys=new Set<string>();

  keep(list:readonly {anchor:Caption;key:string}[]){
    this.byName.clear();
    this.keys.clear();
    for(const {anchor:a,key} of list){
      this.keys.add(key);
      if(a.id||a.guide||a.destination)continue;
      const old=this.byName.get(a.text);
      if(old)old.push(a);
      else this.byName.set(a.text,[a]);
    }
  }
  has(key:string){return this.keys.has(key);}
  match(a:Caption) {
    const group=this.byName.get(a.text);
    if(group)for(const old of group){
      if(old===a)return a;
      if(a.role===old.role&&Math.abs(a.x-old.x)<=.625&&Math.abs(a.y-old.y)<=.625&&
         a.rank===old.rank&&Math.abs(Math.sin(a.angle-old.angle))<.04)return old;
    }
    return a;
  }
}
