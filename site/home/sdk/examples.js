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

function route(map, {progress}, {RouteCamera}) {
  // Southbound I-93. Each point includes the deck height in metres.
  const deck = [
    [-71.06478089, 42.36992908, 20.67],
    [-71.06435712, 42.36957011, 20.04],
    [-71.06385339, 42.36914340, 18.65],
    [-71.06199040, 42.36756527, 7.68],
    [-71.06178251, 42.36738917, 4.72]
  ]
  const trip = new RouteCamera(deck)
  const screen = map.getContainer()
  let position = progress * trip.length
  function height(m) {
    let i = 1
    while (i < deck.length - 1 && trip.distanceAt(i) < m) i++
    const start = trip.distanceAt(i - 1)
    const t = (m - start) / (trip.distanceAt(i) - start)
    return deck[i - 1][2] * (1 - t) + deck[i][2] * t
  }
  function follow() {
    cue.hidden = screen.clientWidth < 380
    const metres = Math.ceil(trip.length - position)
    const instruction = metres ? '↑ I-93 S · ' + metres + ' m' : 'Arrived'
    if (cue.textContent !== instruction) cue.textContent = instruction
    const {altitude, ...view} = trip.viewAt(position, {
      width: screen.clientWidth, height: screen.clientHeight,
      pitch: 65, zoomBias: 0.62, bearingOffset: 5, padding: {bottom: 68}
    })
    map.jumpTo({...view, elevation: height(position)})
  }

  // Project the guidance onto the raised roadway.
  const layer = document.createElement('canvas')
  layer.style.cssText = 'position:absolute;inset:0;pointer-events:none'
  screen.append(layer)
  const ctx = layer.getContext('2d')
  function draw() {
    const w = screen.clientWidth, h = screen.clientHeight
    if (layer.width !== w * 2 || layer.height !== h * 2) {
      layer.width = w * 2
      layer.height = h * 2
      layer.style.width = w + 'px'
      layer.style.height = h + 'px'
    }
    ctx.setTransform(2, 0, 0, 2, 0, 0)
    ctx.clearRect(0, 0, w, h)
    if (map.tiltshift.city !== 'boston') return
    const point = m => map.tiltshift.project(trip.pointAt(m), height(m) + 0.25)
    const [x, y] = point(position)
    if (!Number.isFinite(x + y)) return
    // Narrow the route into the distance.
    const end = Math.min(position + 120, trip.length)
    ctx.lineCap = 'round'
    for (let i = 0; i < 32; i++) {
      const at = t => point(position + (end - position) * t / 32)
      ctx.beginPath()
      ctx.moveTo(...at(i))
      ctx.lineTo(...at(i + 1))
      ctx.strokeStyle = '#146eff'
      ctx.lineWidth = 10 - i / 4
      ctx.stroke()
    }
    ctx.translate(x, y)
    ctx.rotate((trip.bearingAt(position) - map.getBearing()) * Math.PI / 180)
    ctx.beginPath()
    ctx.moveTo(0, -21)
    ctx.lineTo(16, 14)
    ctx.lineTo(0, 8)
    ctx.lineTo(-16, 14)
    ctx.closePath()
    ctx.fillStyle = '#146eff'
    ctx.fill()
    ctx.strokeStyle = 'white'
    ctx.lineWidth = 3
    ctx.stroke()
    ctx.beginPath()
    ctx.moveTo(0, -18)
    ctx.lineTo(13, 11)
    ctx.lineTo(0, 6)
    ctx.fillStyle = '#0644b2'
    ctx.fill()
  }
  map.on('render', draw)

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
  let frame, last, visible = false
  let playing = position < trip.length && !matchMedia('(prefers-reduced-motion: reduce)').matches
  function seek(fraction) {
    position = fraction * trip.length
    if (!playing) sync()
    follow()
    button.dispatchEvent(new CustomEvent('progress', {detail: fraction}))
  }
  function tick(now) {
    const dt = Math.min(now - (last ?? now), 100)
    last = now
    seek(Math.min(1, (position + dt * 0.015) / trip.length))
    if (position >= trip.length) pause()
    else frame = requestAnimationFrame(tick)
  }
  function sync() {
    cancelAnimationFrame(frame)
    last = undefined
    if (playing && visible && !document.hidden) frame = requestAnimationFrame(tick)
    button.textContent = position >= trip.length ? '↻  Replay'
      : playing ? 'Ⅱ  Pause' : '▶  Play'
  }
  function pause() {
    playing = false
    sync()
  }
  button.onclick = () => {
    if (position >= trip.length) seek(0)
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
    map.off('render', draw)
    map.off('resize', follow)
    cue.remove()
    layer.remove()
    button.remove()
  }
  map.on('remove', remove)
  follow()
  sync()
  map.tiltshift.whenIdle().then(() => {
    if (screen.contains(button)) observer.observe(screen)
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
  start:{title:'Start with a place',note:'Give your map a height and choose a landmark. Drag to explore the streets around it.'},
  highlight:{title:'Highlight a building',note:'Choose a color. The light and shadow on each facade stay visible.',run:building},
  route:{title:'Cross the Zakim Bridge',note:'Follow I-93 south over the Charles River toward downtown Boston. Drag the slider to explore the crossing.',run:route,
    view:{center:[-71.06478,42.36993],zoom:18.8,bearing:139,pitch:64,elevation:21}},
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
