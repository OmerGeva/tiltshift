// The source shown in the playground is the body of each example below.
// Keep these functions self-contained. The download tests run them in a new page.
function building(map, {color}) {
  const city = map.tiltshift
  const mark = city.highlightBuilding(
    'flatiron',
    {color, opacity: 0.3}
  )
  return mark
}

function inspect(map) {
  const city = map.tiltshift
  city.popover('flatiron')
  const stop = city.inspectBuildings()
  return stop
}

function crossing(map, RouteCamera) {
  const deck = [
    [-71.06478089, 42.36992908, 20.67],
    [-71.06435712, 42.36957011, 20.04],
    [-71.06385339, 42.36914340, 18.65],
    [-71.06199040, 42.36756527, 7.68],
    [-71.06178251, 42.36738917, 4.72]
  ]
  const trip = new RouteCamera(deck)
  const route = map.tiltshift.addElevatedRoute('zakim-bridge', deck)
  const finish = trip.length * 0.8

  function follow(position) {
    const ahead = position + 10
    const height = map.getContainer().clientHeight
    const focal = height / (2 * Math.tan(26 * Math.PI / 180))
    const zoom = Math.min(21.5, Math.log2(57800 * focal / 34))
    if (Math.abs(map.getVerticalFieldOfView() - 52) > 0.01) map.setVerticalFieldOfView(52)
    route.update(position)
    map.jumpTo({
      center: trip.pointAt(ahead), elevation: route.elevation(ahead),
      bearing: trip.bearingAt(position), pitch: 68, zoom
    })
  }
  return {route, finish, follow}
}

function loop(follow, finish, progress) {
  let position = progress * finish
  let last, frame
  function tick(now) {
    const dt = Math.min(now - (last ?? now), 100)
    last = now
    position = (position + dt * 0.015) % finish
    follow(position)
    frame = requestAnimationFrame(tick)
  }
  frame = requestAnimationFrame(tick)
  return () => cancelAnimationFrame(frame)
}

function route(map, {progress}, {RouteCamera}) {
  const screen = map.getContainer()
  const oldFov = map.getVerticalFieldOfView()
  const cue = document.createElement('span')
  cue.style.cssText = [
    'position:absolute;left:50%;top:17px;pointer-events:none',
    'transform:translateX(-50%);padding:5px 10px;border-radius:12px',
    'color:white;background:#0a1b39ed;font:600 13px system-ui',
    'white-space:nowrap;line-height:28px;font-variant-numeric:tabular-nums'
  ].join(';')
  screen.append(cue)
  const button = document.createElement('button')
  button.type = 'button'
  button.style.cssText = [
    'position:absolute;top:14px;left:14px;z-index:2',
    'border:2px solid white;border-radius:24px;padding:0 18px;height:46px',
    'background:#0959db;color:white;cursor:pointer',
    'box-shadow:0 2px 10px #001a4540;font:650 16px system-ui'
  ].join(';')
  screen.append(button)
  let visible = false, current = progress
  let playing = progress < 1 && !matchMedia('(prefers-reduced-motion: reduce)').matches
  const {route, finish, follow: move} = crossing(map, RouteCamera)
  let stop
  function display(position) {
    move(position)
    current = position / finish
    cue.hidden = screen.clientWidth < 380
    const metres = Math.ceil(finish - position)
    const instruction = metres ? '↑ I-93 S · ' + metres + ' m' : 'Arrived'
    if (cue.textContent !== instruction) cue.textContent = instruction
    button.dispatchEvent(new CustomEvent('progress', {detail: current}))
  }
  function follow() {
    display(current * finish)
  }
  function seek(fraction) {
    display(fraction * finish)
    if (!playing) sync()
  }
  function sync() {
    stop?.()
    if (playing && visible && !document.hidden) stop = loop(display, finish, current)
    button.textContent = current >= 1 ? '↻  Replay'
      : playing ? 'Ⅱ  Pause' : '▶  Play'
  }
  function pause() {
    playing = false
    sync()
  }
  button.onclick = () => {
    if (current >= 1) seek(0)
    playing = !playing
    sync()
  }
  button.onpointerdown = event => event.stopPropagation()
  const observer = new IntersectionObserver(([entry]) => {
    visible = entry.intersectionRatio >= 0.35
    sync()
  }, {threshold: 0.35})
  document.addEventListener('visibilitychange', sync)
  map.on('resize', follow)
  function remove() {
    pause()
    map.off('remove', remove)
    observer.disconnect()
    document.removeEventListener('visibilitychange', sync)
    route.remove()
    map.setVerticalFieldOfView(oldFov)
    map.off('resize', follow)
    cue.remove()
    button.remove()
  }
  map.on('remove', remove)
  follow()
  sync()
  map.tiltshift.whenIdle().then(() => {
    if (screen.contains(button)) {
      follow()
      observer.observe(screen)
    }
  })
  return {button, pause, seek, follow, remove}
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
  start:{view:{place:'smithsonian-castle'},title:'Start with a place',note:'Give your map a height and choose a landmark. Drag to explore the streets around it.'},
  highlight:{title:'Highlight a building',note:'Choose a color. The light and shadow on each facade stay visible.',run:building},
  route:{title:'Cross the Zakim Bridge',note:'Follow I-93 south over the Charles River toward downtown Boston. Drag the slider to explore the crossing.',run:route,
    view:{center:[-71.06478,42.36993],zoom:18.8,bearing:139,pitch:59,elevation:21}},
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

export const colors=['#ffc21a','#146eff','#00a783','#8744ed','#e82776']
export const modelFor=name=>name==='plane'?plane():name
export const initial=()=>({color:colors[0],progress:0,buildingOpacity:.34,model:'taxi',theme:'night'})
export const tiles='/tiles/'
export const viewFor=id=>examples[id].view??{place:'flatiron'}
export const opening=(id,theme,base=tiles)=>({
  world:false,labels:false,theme,tiles:base,...viewFor(id)
})

const literal=value=>typeof value==='string'?"'"+value+"'":Array.isArray(value)?'['+value.join(', ')+']':String(value)
const body=fn=>fn.toString().split('\n').slice(1,-1).filter(line=>!line.startsWith('  return ')).map(line=>line.slice(2)).join('\n')
export function planeSource(){
  return plane.toString().split('\n').slice(1,-1).map(line=>line.slice(2)).join('\n').replace(/^return /,'')
}

export function snippet(id,state,theme,base=tiles,mode='snippet'){
  const {run,marker}=examples[id]
  const parts=[]
  if(id==='route'&&mode!=='html')parts.push('// Requires the source build or HTML download.')
  const imports=[]
  if(id==='start'||mode!=='snippet')imports.push('createMap')
  if(id==='route')imports.push('RouteCamera')
  if(mode!=='html'&&imports.length)parts.push("import { "+imports.join(', ')+" } from '@tiltshift-maps/sdk'")
  if(id==='start'||mode!=='snippet'){
    if(mode!=='html'){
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
  if(id==='route'){
    if(mode==='snippet')parts.push(body(crossing),'',body(loop))
    else parts.push(crossing.toString(),'',loop.toString(),'',body(run))
  }else if(run)parts.push(body(run))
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
