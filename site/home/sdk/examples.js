// The source shown in the playground is the body of each example below.
// Keep these functions self-contained. The download tests run them in a new page.
function building(map, {color}) {
  const city = map.tiltshift
  const mark = city.highlightBuilding(
    'flatiron',
    {color, opacity: 0.5}
  )
  return mark
}

function inspect(map) {
  const city = map.tiltshift
  city.popover('flatiron')
  const stop = city.inspectBuildings()
  return stop
}

function route(map, {progress}) {
  const city = map.tiltshift
  const style = {
    color: ['#00a3ff', '#603cff', '#ff2368'],
    width: 9,
    progress
  }
  const line = city.addPolyline([
    [-73.987748, 40.744074],
    [-73.988966, 40.742387],
    [-73.989320, 40.741922],
    [-73.990071, 40.740888],
    [-73.986902, 40.739551]
  ], style)
  return line
}

function area(map, {buildingOpacity}) {
  const city = map.tiltshift
  const style = {
    color: '#008f84',
    opacity: 0.26,
    buildingOpacity
  }
  const district = city.highlightArea([
    [-73.992023, 40.740907],
    [-73.990266, 40.743336],
    [-73.988503, 40.742598],
    [-73.988817, 40.742165],
    [-73.986774, 40.741310],
    [-73.988217, 40.739314]
  ], style)
  return district
}

function vehicle(map, {model}, {Marker}) {
  const marker = new Marker({anchor: 'center'})
    .setLngLat([-73.989067, 40.742252])
    .setRotation(210)
    .addTo(map)

  const city = map.tiltshift
  const icon = city.positionMarker(marker, {
    model,
    size: 70,
    maxWidth: 5.5
  })
  return {icon, marker}
}

function plane() {
  return {
    parts: [{
      color: '#e12b75',
      positions: [
        0, 1, 0.16,  -0.62, -1, 0,
        0, -0.55, 0.46,  0.62, -1, 0,
        0, -0.85, 0
      ],
      indices: [
        0, 1, 2,  0, 2, 3,  0, 4, 1,
        0, 3, 4,  1, 4, 2,  2, 4, 3
      ]
    }]
  }
}

function fly(map) {
  map.tiltshift.show('empire-state', {
    duration: 2600
  })
}

function light(map, {theme}) {
  map.tiltshift.setTheme(theme, {
    duration: 900
  })
}

function native(map, _, {Marker}) {
  const pin = new Marker({color: '#0963db'})
    .setLngLat([-73.989652, 40.741016])
    .addTo(map)

  const detach = map.tiltshift.anchor(pin, {
    altitude: 95,
    occlude: false
  })
  return {pin, detach}
}

export const examples={
  start:{title:'Start with a place',note:'Give your map a height and choose a landmark. Drag to explore the streets around it.'},
  highlight:{title:'Highlight a building',note:'Choose a color. The light and shadow on each facade stay visible.',run:building},
  route:{title:'Color a route',note:'Drag the slider to move the end of the gradient along Fifth Avenue.',run:route,
    view:{center:[-73.98912,40.74175],zoom:16.38,bearing:70,pitch:19}},
  model:{title:'Swap the navigation icon',note:'Try the built-in models or open a Y-up OBJ up to 2 MiB. The file stays in your browser.',run:vehicle,
    view:{center:[-73.989061,40.742260],zoom:20.02,bearing:-127,pitch:54,elevation:1},marker:true},
  popover:{view:{center:[-73.98965,40.74102],zoom:17.02,bearing:-138,pitch:53,elevation:60},title:'Inspect a building',note:'Select a roof or facade. Rotate the map to see the card follow its building.',run:inspect},
  area:{title:'Tint a neighborhood',note:'Adjust the tint on the buildings independently of the polygon on the ground.',run:area,
    view:{center:[-73.9894,40.7411],zoom:16.34,bearing:28.8,pitch:29}},
  fly:{title:'Fly to a landmark',note:'Travel from the Flatiron Building to the Empire State Building by its catalog ID.',run:fly},
  night:{title:'Change the light',note:'Switch between day and night. The light changes across the whole page.',run:light},
  libre:{title:'Pin a point above the street',note:'Anchor a regular MapLibre marker to a rooftop, 95 metres above local ground.',run:native,marker:true,
    // In the guide only. The landing page has no tab for it.
    guide:true}
}

export const colors=['#ff6038','#146eff','#00a783','#8744ed','#e82776']
export const modelFor=name=>name==='plane'?plane():name
// Coral gets lost among the lit windows, so night starts with blue.
export const tint=theme=>colors[theme==='night'?1:0]
export const initial=(theme='day')=>({color:tint(theme),progress:.83,buildingOpacity:.34,model:'taxi',theme:'night'})
export const tiles='/tiles/'
export const opening=(id,theme,base=tiles)=>({
  world:false,labels:false,theme,tiles:base,...(examples[id].view??{place:'flatiron'})
})

const literal=value=>typeof value==='string'?"'"+value+"'":Array.isArray(value)?'['+value.join(', ')+']':String(value)
const body=fn=>fn.toString().split('\n').slice(1,-1).filter(line=>!line.startsWith('  return ')).map(line=>line.slice(2)).join('\n')
export function planeSource(){
  return plane.toString().split('\n').slice(1,-1).map(line=>line.slice(2)).join('\n').replace(/^return /,'')
}

export function snippet(id,state,theme,base=tiles,mode='snippet'){
  const {run,marker}=examples[id]
  const parts=[]
  if(id==='start'||mode!=='snippet'){
    if(mode!=='html'){
      parts.push("import { createMap } from '@tiltshift-maps/sdk'")
      if(marker)parts.push("import { Marker } from 'maplibre-gl'")
      parts.push("import 'maplibre-gl/dist/maplibre-gl.css'",'')
    }
    const setup=opening(id,id==='night'?(state.theme==='night'?'day':'night'):theme,base)
    parts.push("const map = await createMap({","  container: 'map',",
      Object.entries(setup).map(([k,v])=>'  '+k+': '+literal(v)).join(',\n'), '})')
    if(run)parts.push('')
  }else if(marker)parts.push("import { Marker } from 'maplibre-gl'",'')
  if(id==='highlight')parts.push('const color = '+literal(state.color))
  if(id==='route')parts.push('const progress = '+literal(state.progress))
  if(id==='area')parts.push('const buildingOpacity = '+literal(state.buildingOpacity))
  if(id==='night')parts.push('const theme = '+literal(state.theme))
  if(id==='model'){
    if(typeof state.model==='object'){
      const path='./'+encodeURIComponent(state.file).replaceAll("'",'%27')
      const obj=mode==='html'?"JSON.parse(document.querySelector('#obj').textContent)":
        'await fetch('+literal(path)+').then(r => r.text())'
      parts.push('const model = {','  obj: '+obj+',','  color: '+literal(state.model.color),'}','')
    }else parts.push('const model = '+(state.model==='plane'?planeSource():literal(state.model)),'')
  }
  if(run)parts.push(body(run))
  return parts.join('\n')
}

// All code tokens are text nodes, including URLs and quoted strings.
export function paint(el,code){
  const tokens=/('[^'\n]*')|(\b(?:import|from|new|const|await|false|true)\b)|(\b\w+(?=\())/g
  let start=0
  el.replaceChildren()
  for(const m of code.matchAll(tokens)){
    el.append(code.slice(start,m.index))
    const token=document.createElement(m[1]?'s':m[2]?'i':'u')
    token.textContent=m[0]
    el.append(token)
    start=m.index+m[0].length
  }
  el.append(code.slice(start))
}
