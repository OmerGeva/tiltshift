import {examples,snippet} from './examples.js'
import {release} from './release.js'

async function read(path,as='text'){
  const response=await fetch(path)
  if(!response.ok)throw Error('Could not load '+path)
  if(as==='text')return response.text()
  const js=new Blob([await response.arrayBuffer()],{type:'text/javascript'})
  return new Promise((resolve,reject)=>{
    const reader=new FileReader()
    reader.onload=()=>resolve(reader.result)
    reader.onerror=()=>reject(reader.error)
    reader.readAsDataURL(js)
  })
}

// Keep the editable program above the embedded assets. Only tiles need a network.
export async function download(id,state,theme){
  const [sdk,libre,worker,css,license,notices]=await Promise.all([
    read('/map.js','module'),read('/maplibre-gl.mjs','module'),read('/maplibre-gl-worker.mjs','module'),
    read('/maplibre-gl.css'),read('/home/sdk/license.txt'),read('/maplibre-license.txt')
  ])
  const code=snippet(id,state,theme,release.tiles,'html')
  const imports=JSON.stringify({imports:{'@tiltshift-maps/sdk':sdk,'maplibre-gl':libre}})
  // Imported geometry is inert data. A model can contain arbitrary text,
  // including a script closing tag. Only include it for the model example.
  const obj=id==='model'&&typeof state.model==='object'?JSON.stringify(state.model.obj).replaceAll('<','\\u003c'):''
  const html=[
    '<!doctype html>','<html lang="en">','<meta charset="utf-8">',
    '<meta name="viewport" content="width=device-width,initial-scale=1">',
    '<title>'+examples[id].title+' · Tiltshift</title>',
    '<style>html, body, #map { margin: 0; height: 100%; }</style>',
    '<div id="map" aria-busy="true"></div>',
    '<script>',
    '// Edit this example. Keep an internet connection for city tiles.',
    'async function start({ createMap, RouteCamera, RouteFollower }, { Marker }) {',
    code.split('\n').map(line=>line?'  '+line:'').join('\n'),
    '  return map','}','</script>','',
    obj?'<script type="application/json" id="obj">'+obj+'</script>':'',
    '<!-- Bundled runtime and licenses -->',
    '<script type="importmap">'+imports+'</script>',
    '<script id="worker" type="text/plain">'+worker+'</script>',
    '<style>'+css+'</style>',
    '<script type="module">',
    "import * as sdk from '@tiltshift-maps/sdk'",
    "import * as libre from 'maplibre-gl'",
    "const container = document.querySelector('#map')",
    'try {',
    "  const worker = await fetch(document.querySelector('#worker').textContent)",
    '  libre.setWorkerUrl(URL.createObjectURL(await worker.blob()))',
    '  const map = await start(sdk, libre)',
    '  await map.tiltshift.whenIdle()',
    '} catch (error) {',
    "  container.textContent = 'Map unavailable. Check your connection and WebGL support. ' + error.message",
    '  console.error(error)',
    '} finally {',
    "  container.setAttribute('aria-busy', 'false')",
    '}',
    '</script>',
    '<template id="licenses"><pre>'+(license+'\n'+notices).replaceAll('&','&amp;').replaceAll('<','&lt;')+'</pre></template>',
    '</html>'
  ].join('\n')
  const a=document.createElement('a')
  a.download='tiltshift-'+id+'.html'
  a.href=URL.createObjectURL(new Blob([html],{type:'text/html'}))
  a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),30000)
}
