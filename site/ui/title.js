// The Worker writes these into the page and the map keeps them up to date.
export const mapTitle=(city,place)=>(place?place+' 3D model · '+city:city+' 3D map')+' · Tiltshift'
export const mapHeading=(city,place)=>place?'3D model of '+place+', '+city:city+' 3D map'
