// The Somerset survey covers a single lot outside the New York pack.
// Keep the surrounding streets on the world basemap. Four-metre cells
// feather the transition at the lawn instead of across a whole block.
export function somerset(){
  const width=256,height=256
  const rows=[]
  for(let j=0;j<height;j++){
    const y=(j+.5-height/2)*4
    const row=new Uint8Array(width)
    for(let i=123;i<133;i++){
      const x=(i+.5-width/2)*4
      if(Math.abs(y-.093*x)<26)row[i]=168
    }
    rows.push(String.fromCharCode(...row))
  }
  const home={center:[-74.49486499,40.51333267],zoom:21.13,pitch:69,bearing:-12,altitude:3.05}
  return {
    id:'somerset',name:'Somerset',tiles:'https://tiles.tiltshiftmaps.com/examples/56fc24ab/',
    origin:[-74.49486739,40.5133524],scale:[84750.95470514226,111044.51360088318],
    bounds:[-512,-512,512,512],coverage:{width,height,values:btoa(rows.join(''))},home,
    places:[{id:'colonial',name:'Somerset Colonial',group:'building',order:99,frame:840,...home}],
    attribution:[
      {name:'USGS 3DEP',href:'https://www.usgs.gov/3d-elevation-program'},
      {name:'NJ Office of GIS · site geometry interpreted by Tiltshift contributors',href:'https://www.nj.gov/njgin/edata/imagery/'}
    ]
  }
}
