import {GeolocateControl,Marker} from 'maplibre-gl'

// Browsers ask for location only after the control is pressed. MapLibre
// owns permission, watch, accuracy fit and the follow/background states.
export function addLocation(map,slot,notify){
  const control=new GeolocateControl({
    showUserLocation:false,showAccuracyCircle:false,trackUserLocation:true,
    positionOptions:{enableHighAccuracy:true,maximumAge:5000,timeout:15000},
    fitBoundsOptions:{maxZoom:17.3,pitch:30,duration:1000,padding:54}
  })
  const ui=control.onAdd(map)
  slot.append(ui)
  const button=ui.querySelector('button')
  const element=document.createElement('div')
  element.className='location'
  element.setAttribute('role','img')
  element.setAttribute('aria-label','Current location')
  const marker=new Marker({element,anchor:'center',subpixelPositioning:true,rotationAlignment:'map'})
  const active=()=>button.getAttribute('aria-pressed')==='true'
  const id='current-accuracy'
  let binding
  function clear(){
    binding?.remove()
    binding=undefined
    marker.remove()
    if(map.getLayer(id)){
      map.borough.drape([])
      map.removeLayer(id)
      map.removeSource(id)
    }
  }
  function confidence(center,radius){
    // One CSS pixel at zoom zero scales by 2^zoom. Draw the reported
    // accuracy as a native circle on the street, beneath the buildings.
    const mpp=40075016.68558*Math.cos(center[1]*Math.PI/180)/512
    const r=radius/mpp
    const data={type:'Feature',geometry:{type:'Point',coordinates:center},properties:{r}}
    if(map.getSource(id))map.getSource(id).setData(data)
    else{
      map.addSource(id,{type:'geojson',data})
      map.addLayer({id,type:'circle',source:id,paint:{
        'circle-pitch-alignment':'map','circle-pitch-scale':'map',
        'circle-radius':['interpolate',['exponential',2],['zoom'],0,['get','r'],22,['*',4194304,['get','r']]],
        'circle-color':['case',['global-state','bk-night'],'#48c5ff','#0879ff'],
        'circle-opacity':.14,'circle-stroke-width':1.2,'circle-stroke-opacity':.45,
        'circle-stroke-color':['case',['global-state','bk-night'],'#85dfff','#168bff']
      }})
      map.borough.drape(id)
    }
  }
  control.on('geolocate',({coords})=>{
    if(!active())return
    notify('')
    const {longitude,latitude,accuracy,heading}=coords
    const center=[longitude,latitude],directed=Number.isFinite(heading)&&heading>=0
    confidence(center,accuracy)
    marker.setLngLat(center).setRotation(directed?heading:0)
    if(binding)binding.update({showHeading:directed})
    else binding=map.borough.positionMarker(marker.addTo(map),{showHeading:directed})
  })
  control.on('trackuserlocationend',()=>queueMicrotask(()=>{if(!active())clear()}))
  control.on('error',e=>{
    clear()
    notify(e.code===1?'Allow location in your browser to see where you are.':'Couldn’t get your location. Try again outdoors.')
  })
  map.on('remove',()=>control.onRemove())
  return active
}
