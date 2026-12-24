// The Worker writes these into the page and the map keeps them up to date.
export const mapTitle=(city,place)=>(place?place+' in 3D · '+city:city+' 3D map')+' · Tiltshift'
export const mapHeading=(city,place)=>place?place+' in 3D, '+city:city+' 3D map'
