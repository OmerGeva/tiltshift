// Editorial text positions chosen on the explorer's own city surveys.
// These are points for lettering, not boundaries or a geocoder.
const districts={
  'new-york':[
    ['Harlem',-73.946,40.811],['Upper West Side',-73.978,40.787],
    ['Upper East Side',-73.957,40.774],['Midtown',-73.98365,40.75849],
    ["Hell’s Kitchen",-73.9934,40.7631],['Hudson Yards',-74.001,40.754],
    ['Murray Hill',-73.977,40.748],['Chelsea',-74.001,40.746],
    ['Flatiron',-73.989,40.741],['West Village',-74.004,40.735],
    ['Greenwich Village',-73.997,40.73],['East Village',-73.984,40.726],
    ['SoHo',-74.001,40.724],['Lower East Side',-73.986,40.717],
    ['Tribeca',-74.009,40.717],['Financial District',-74.009,40.707],
    ['Dumbo',-73.988,40.703],['Brooklyn Heights',-73.996,40.697],
    ['Downtown Brooklyn',-73.985,40.692],['Williamsburg',-73.957,40.713],
    ['Greenpoint',-73.954,40.73],['Long Island City',-73.947,40.745],
  ],
  boston:[
    ['Charlestown',-71.062,42.376],['North End',-71.055,42.365],
    ['Beacon Hill',-71.068,42.359],['Downtown',-71.058,42.356],
    ['Seaport',-71.044,42.35],['Back Bay',-71.081,42.351],
    ['South End',-71.073,42.341],['Fenway',-71.099,42.344],
    ['Kenmore',-71.096,42.349],['Mission Hill',-71.105,42.332],
    ['Cambridgeport',-71.109,42.357],['Kendall Square',-71.086,42.362]
  ]
}
const anchors=Object.fromEntries(Object.entries(districts).map(([city,entries])=>[city,
  entries.map(([name,x,y])=>({name,center:[x,y],kind:'district'}))]))
// Secondary anchors well inside the park. The survey's polygon centroids
// can all be offscreen when the camera is close to the ground.
for(const center of [[-73.97227,40.77266],[-73.9668,40.7812],[-73.96646,40.78539],[-73.96416,40.79335]])
  anchors['new-york'].push({name:'Central Park',center,kind:'park'})
export const placesFor=city=>anchors[city]
