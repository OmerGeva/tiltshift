import {pose,streetView,type Catalog} from './catalog';

/** The city and camera that a new map starts with. No view if the caller
 * supplies a center. */
export function opening(directory:Catalog,city:string|undefined,place:string|undefined,placed:boolean,
  {clientWidth:width,clientHeight:height}:HTMLElement) {
  const region=city?directory.cities.find(r=>r.id===city):place?
    directory.cities.find(r=>r.places.some(p=>p.id===place)):undefined;
  if(city&&!region)throw Error('Unknown city '+city);
  const model=place?region?.places.find(m=>m.id===place):undefined;
  if(place&&!model)throw Error('Unknown place '+place);
  const chosen=model??(!placed&&region?.places[0]);
  const preset=chosen?pose(chosen,width,height):region?.home;
  const view=region&&preset&&!placed?
    streetView(preset,region,Math.max(1,height*1.58,width*.82)):undefined;
  return {region,view};
}
