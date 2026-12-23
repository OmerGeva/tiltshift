const anchors={'new-york':[]}
// Secondary anchors well inside the park. The survey's polygon centroids
// can all be offscreen when the camera is close to the ground.
for(const center of [[-73.97227,40.77266],[-73.9668,40.7812],[-73.96646,40.78539],[-73.96416,40.79335]])
  anchors['new-york'].push({name:'Central Park',center,kind:'park'})
export const placesFor=city=>anchors[city]
