import type {CalculateTileZoomFunction,ExpressionSpecification as Expr,FilterSpecification,LayerSpecification,
  Map as Host,RasterTileSource,SkySpecification,StyleSpecification,VectorSourceSpecification} from 'maplibre-gl';
import {addSigns} from './signs';
import {coverCredit,coverIndex,hasCover} from './cover';
import {rootURL,survey} from './catalog';
import type {TiltshiftLayer} from './layer';
import type {Theme} from './types';

/** An OpenMapTiles-compatible TileJSON URL or vector source, e.g. PMTiles.
 * The default service is external. Set false to use only bundled data. */
export type WorldSource=string|VectorSourceSpecification|false;
export const OPENFREEMAP='https://tiles.openfreemap.org/planet';
const earth='bk-earth',planet='bk-planet',relief='bk-relief',blocks='bk-blocks';
const reliefURL=(tiles:string|undefined,theme:Theme)=>new URL(rootURL(tiles),document.baseURI).href+'earth/'+theme+'/{z}/{x}/{y}.webp';
const tone=(day:string,night:string):Expr=>['case',['==',['global-state','bk-night'],true],night,day];
const land=tone('#f4f1ed','#20283c'),water=tone('#74c6ed','#102842');
const park=tone('#a8dda3','#1e4e47'),leaf=tone('#88cd9f','#18453f');
const ink=tone('#29384a','#f3f5fc'),halo=tone('#faf9f3','#162441');
const line=tone('#ffffff','#4d5c75'),highway=tone('#ffcf79','#e7a565');
const key:Expr=['coalesce',['get','name:en'],['get','name_en'],['get','name:latin'],['get','name'],''];
const kind=(name:string):FilterSpecification=>['==',['get','k'],name];
const types=(...names:string[]):Expr=>['in',['get','class'],['literal',names]];
const textPaint={
  'text-color':ink,'text-halo-color':halo,'text-halo-width':1.6,'text-halo-blur':.4
};
const typeface=['Arial','Helvetica Neue','sans-serif'];

function sky(theme:Theme):SkySpecification {
  const night=theme==='night';
  return {'sky-color':night?'#070f24':'#b7dcf7','horizon-color':night?'#223758':'#f5fbff',
    'fog-color':night?'#182b49':'#deebf3','fog-ground-blend':.16,'horizon-fog-blend':.6,
    'sky-horizon-blend':.7,'atmosphere-blend':0};
}

export function worldStyle(tiles?:string,theme:Theme='day'):StyleSpecification {
  return {version:8,name:'Tiltshift',projection:{type:'globe'},sky:sky(theme),
    light:{anchor:'map',position:[1.3,308,39],color:'#ffffff',intensity:.31},
    state:{'bk-night':{default:theme==='night'}},transition:{duration:380,delay:0},
    sources:{[relief]:{type:'raster',tileSize:512,maxzoom:4,tiles:[reliefURL(tiles,theme)]},
      [earth]:{type:'geojson',data:rootURL(tiles)+'earth.geojson',maxzoom:5,tolerance:.24,
      attribution:'<a href="https://www.naturalearthdata.com/">Natural Earth</a>'}},
    layers:[
      {id:'bk-sea',type:'background',paint:{'background-color':['interpolate',['linear'],['zoom'],4.8,water,5.9,land]}},
      // Above the globe transition the background already uses land.
      // Retire the last Earth tiles with the borders at city scales.
      {id:'bk-land',type:'fill',source:earth,maxzoom:6.5,filter:kind('land'),paint:{'fill-color':land,'fill-antialias':false}},
      {id:'bk-lakes',type:'fill',source:earth,maxzoom:5.9,filter:kind('lake'),paint:{'fill-color':water}},
      {id:relief,type:'raster',source:relief,maxzoom:6.1,
        paint:{'raster-fade-duration':150,'raster-opacity':['interpolate',['linear'],['zoom'],4.83,1,6,0]}},
      {id:'bk-rivers',type:'line',source:earth,filter:kind('river'),maxzoom:5.8,
        paint:{'line-color':tone('#438daf','#1f435a'),'line-opacity':.56,'line-width':['interpolate',['linear'],['zoom'],1,.3,6,1.5]}},
      {id:'bk-borders',type:'line',source:earth,filter:kind('land'),maxzoom:6.5,
        paint:{'line-color':tone('#6e7171','#b0c2d6'),'line-width':.7,'line-opacity':.44}},
      {id:'bk-countries',type:'symbol',source:earth,filter:['all',['==',['get','k'],'country'],['step',['zoom'],false,1.73,['<=',['get','rank'],2],
          2.15,['<=',['get','rank'],3],2.95,['<=',['get','rank'],4],3.65,true]],maxzoom:5.9,
        layout:{'text-field':['upcase',['get','name']],'text-font':typeface,'text-letter-spacing':.11,
          'text-size':['interpolate',['linear'],['zoom'],.5,9,5,13.5],
          'symbol-sort-key':['get','rank'],'text-padding':13},paint:{...textPaint,'text-halo-width':.82,
          'text-halo-color':tone('#f6f6e5a6','#142039b3'),'text-color':tone('#284b50','#ecf6ff')}},
      {id:'bk-cities',type:'symbol',source:earth,filter:kind('city'),minzoom:3.54,maxzoom:5.4,
        layout:{'text-field':['get','name'],'text-font':typeface,'text-size':12,
          'symbol-sort-key':['get','rank'],'text-padding':8},paint:textPaint}
    ]};
}

function planetLayers():LayerSpecification[] {
  const base=(layer:string)=>({source:planet,'source-layer':layer});
  const rank:Expr=['coalesce',['get','rank'],19];
  const night:Expr=['==',['global-state','bk-night'],true];
  const bold=['Arial Bold','Arial','sans-serif'];
  const ground:LayerSpecification[]=[
    {id:'bk-district',type:'fill',...base('landuse'),minzoom:5,
      filter:['!',types('quarter','neighbourhood','suburb','city','town','village')],
      paint:{'fill-color':['match',['get','class'],
        ['industrial','railway','military'],tone('#dedfe5','#252e48'),
        'hospital',tone('#fbd9d9','#52344c'),
        ['university','school','college','kindergarten'],tone('#f6ded2','#473748'),
        ['park','cemetery','grass','garden','recreation_ground','pitch','stadium','golf_course'],park,
        ['retail','commercial','theme_park'],tone('#f7dfbe','#493849'),tone('#e9e6e3','#252f48')]}},
    {id:'bk-forest',type:'fill',...base('landcover'),minzoom:5,
      paint:{'fill-color':['match',['get','class'],'ice',tone('#ffffff','#557389'),
        'sand',tone('#f2debc','#41405a'),'wood',leaf,'farmland',tone('#dfe9cb','#233e46'),
        'wetland',tone('#a4d8cc','#184654'),park],'fill-opacity':.94}},
    {id:'bk-parks',type:'fill',...base('park'),minzoom:5,
      paint:{'fill-color':park,'fill-opacity':['interpolate',['linear'],['zoom'],5,.22,10,.63,14,.42]}},
    {id:'bk-river',type:'line',...base('waterway'),minzoom:7,
      paint:{'line-color':water,'line-width':['interpolate',['exponential',1.55],['zoom'],7,.9,13,2.4,18,17]}},
    {id:'bk-bank',type:'line',...base('water'),minzoom:7,
      paint:{'line-color':tone('#58b6de','#24516b'),'line-opacity':.65,
        'line-width':['interpolate',['exponential',1.45],['zoom'],7,1,14,2.2,19,12]}},
    {id:'bk-water',type:'fill',...base('water'),minzoom:5,paint:{'fill-color':water}},
    {id:'bk-state',type:'line',...base('boundary'),minzoom:5,
      filter:['all',['<=',['coalesce',['get','admin_level'],10],4],['!=',['get','maritime'],1]],
      paint:{'line-color':tone('#8b86a3','#9293ac'),'line-dasharray':[3,2],'line-width':1.1,'line-opacity':.57}},
    {id:'bk-runway',type:'line',...base('aeroway'),minzoom:10,filter:types('runway','taxiway'),
      paint:{'line-color':tone('#c2c1be','#667080'),'line-width':['interpolate',['exponential',2],['zoom'],10,1,17,33]}},
    {id:'bk-wharf',type:'fill',...base('transportation'),minzoom:11,filter:types('pier','bridge'),
      paint:{'fill-color':tone('#ddd7d4','#414861')}},
    {id:'bk-rail',type:'line',...base('transportation'),minzoom:11.8,
      filter:['all',types('rail','transit'),['!=',['get','brunnel'],'tunnel']],
      paint:{'line-color':tone('#9998a1','#747d99'),'line-width':1.2,'line-dasharray':[3,1.6]}}
  ];
  const edges:LayerSpecification[]=[],streets:LayerSpecification[]=[];
  function road(id:string,minzoom:number,classes:string[],size:number,color:Expr,small=false) {
    for(const casing of [true,false]){
      if(small&&casing)continue;
      const major=size>=8;
      const width=size+(casing?(major?2.3:1.5):0);
      const edge=major?tone('#e1b479','#2f3246'):tone('#d4d2d4','#171f32');
      (casing?edges:streets).push({id:'bk-'+id+(casing?'-case':''),type:'line',...base('transportation'),minzoom,
        filter:['all',['==',['geometry-type'],'LineString'],types(...classes)],
        layout:{'line-cap':'round','line-join':'round'},
        paint:{'line-color':casing?edge:color,
          'line-blur':casing&&major?['case',night,2,.4]:0,
          'line-opacity':['case',['==',['get','brunnel'],'tunnel'],.29,casing?.66:small?.88:1],
          'line-width':['interpolate',['exponential',1.47],['zoom'],
            5,major?(casing?1.04:.72):.28,9,width*.224,12,width*.39,15,width,19,width*7.48,22,width*53]}});
    }
  }
  road('path',13,['track','path','pedestrian','footway','cycleway'],1.6,tone('#fffdf5','#607379'),true);
  road('lane',11,['service','minor','unclassified','living_street','residential'],4.9,line);
  road('secondary',8.25,['secondary','tertiary'],6.7,tone('#ffffff','#727d96'));
  road('primary',6.4,['primary'],8.2,tone('#ffedc3','#d9ba82'));
  road('express',5,['motorway','trunk'],10.7,highway);
  const art=['museum','gallery','theatre','arts_centre','library','cinema'];
  const trees=['garden','park','zoo','national_park','nature_reserve','playground'];
  const rail=['railway','station','bus_station','airport'];
  const food=['cafe','bar','restaurant','pub','bakery'];
  const play=['stadium','sports_centre','golf_course'];
  const places=['attraction','monument','historic','castle','viewpoint','university','town_hall'];
  const floor:Expr=['coalesce',['get','render_height'],7];
  return [...ground,...edges,...streets,
    {id:'bk-ferry',type:'line',...base('transportation'),minzoom:10,filter:types('ferry'),
      paint:{'line-dasharray':[3,3],'line-width':1.65,'line-opacity':.76,'line-color':tone('#218bb9','#4c94cc')}},
    {id:'bk-shadow',type:'fill',...base('building'),minzoom:12,
      filter:['!=',['get','hide_3d'],true],
      paint:{'fill-color':tone('#838699','#1e305a'),'fill-translate-anchor':'map',
        'fill-translate':['interpolate',['exponential',1.85],['zoom'],12,['literal',[.55,.8]],16,['literal',[2.6,3.4]],20,['literal',[21,25]]],
        'fill-opacity':.36}},
    {id:'bk-houses',type:'fill-extrusion',...base('building'),minzoom:12,
      filter:['!=',['get','hide_3d'],true],
      // MapLibre adds ambient light to this material. Match the resulting
      // roof to the low-rise survey in both themes, independent of height.
      paint:{'fill-extrusion-color':tone('#d2d0ce','#21355e'),
        'fill-extrusion-height':floor,
        'fill-extrusion-base':['coalesce',['get','render_min_height'],0],
        'fill-extrusion-vertical-gradient':true}},
    {id:'bk-waters',type:'symbol',...base('water_name'),minzoom:6,
      layout:{'text-field':key,'text-font':typeface,'text-letter-spacing':.09,'text-size':12.3,
        'symbol-placement':'line','symbol-spacing':490,'text-padding':14},
      paint:{'text-color':tone('#197699','#64abcf'),'text-halo-color':water,'text-halo-width':1}},
    {id:'bk-poi',type:'symbol',...base('poi'),minzoom:13.4,
      filter:['all',['has','name'],['step',['zoom'],types(...art,...places,...rail,...play),
        15,types(...art,...places,...rail,...play,...trees,'hospital'),17,types(...art,...places,...rail,...play,...trees,'hospital',...food)]],
      layout:{'text-field':key,'text-font':typeface,'text-size':12,'text-max-width':9,
        'text-anchor':'top','text-offset':[0,1.03],'text-padding':10,'symbol-sort-key':rank,
        'icon-image':['match',['get','class'],art,'bk-arts',trees,'bk-tree',rail,'bk-rail',
          food,'bk-food',play,'bk-field','hospital','bk-care','bk-star'],'icon-size':.78,'icon-padding':8},
      paint:{...textPaint,'text-halo-width':1.85,'text-color':['match',['get','class'],
        trees,tone('#246445','#77e0ae'),art,tone('#63418f','#e0ceff'),food,tone('#87401d','#ffd0a3'),
        rail,tone('#124885','#b5deff'),tone('#65365b','#ffe0ee')]}},
    {id:'bk-street-names',type:'symbol',...base('transportation_name'),minzoom:12.07,
      filter:['all',['has','name'],['step',['zoom'],types('motorway','trunk','primary','secondary'),
        14,types('motorway','trunk','primary','secondary','tertiary'),
        15,['!',types('path','service','transit','rail','ferry','track')]]],
      layout:{'text-field':['get','name'],'text-font':bold,
        'text-size':['interpolate',['linear'],['zoom'],12,10.8,14,11.6,16,13.1,18,15.5,20,17.1],
        'text-letter-spacing':.012,'text-keep-upright':true,'text-pitch-alignment':'viewport',
        'text-max-angle':22,'symbol-placement':'line',
        'symbol-sort-key':['match',['get','class'],['motorway','trunk'],0,['primary','secondary'],1,'tertiary',2,3],
        'symbol-spacing':['interpolate',['linear'],['zoom'],12,445,16,301,19,284],'text-padding':7},
      paint:{...textPaint,'text-color':tone('#495669','#edf3ff'),'text-halo-width':1.4,
        'text-opacity':['interpolate',['linear'],['zoom'],12,0,13.2,.93,
          14,['case',types('tertiary'),0,.94],15,['case',types('motorway','trunk','primary','secondary','tertiary'),.96,0],16.05,1]}},
    {id:'bk-district-names',type:'symbol',...base('place'),minzoom:9,maxzoom:16,
      filter:types('suburb','neighbourhood','quarter','island'),
      layout:{'text-field':['upcase',key],'text-font':typeface,'text-letter-spacing':.095,'text-size':11.5,
        'symbol-sort-key':rank,'text-max-width':12,'text-padding':30},
      paint:{...textPaint,'text-color':tone('#656479','#b2b9d3'),'text-halo-width':1.3}},
    {id:'bk-towns',type:'symbol',...base('place'),minzoom:5.3,maxzoom:14.4,
      filter:['step',['zoom'],types('state','country'),7.45,types('state','town'),10,types('town','village','hamlet')],
      layout:{'text-field':key,'text-font':typeface,'text-size':['match',['get','class'],'town',13.4,'state',14,12],
        'text-padding':19,'symbol-sort-key':rank},paint:{...textPaint,'text-color':tone('#4f5565','#c1cbe1')}},
    {id:'bk-places',type:'symbol',...base('place'),minzoom:5,maxzoom:13,
      filter:types('city'),layout:{'text-field':key,'text-font':bold,
        'text-size':['interpolate',['linear'],['zoom'],5,['case',['<=',rank,2],16,13],10,
          ['case',['<=',rank,2],23,16],13,['case',['<=',rank,2],25,17]],
        'text-letter-spacing':.01,'text-padding':15,'symbol-sort-key':rank},
      paint:{...textPaint,'text-halo-width':2}}
  ];
}

// A coarse test avoids downloading the index elsewhere. The exact sparse
// rows decide which XYZ tiles can be requested, including wrapped worlds.
function nearUS(map:Host){
  const b=map.getBounds();
  const west=b.getWest(),east=b.getEast()+(b.getEast()<west?360:0);
  const turn=Math.floor((east+190)/360);
  return b.getNorth()>=18&&b.getSouth()<=72&&west<=-66+360*turn;
}

const coverId='bk-land-cover';

// At steep pitch the apparent area of a ground tile falls as distance³.
// Keep the host's adaptive detail beyond the neighborhoods in focus.
const buildingZoom:CalculateTileZoomFunction=(zoom,along,height,center)=>{
  const distance=Math.hypot(along,height);
  const detail=zoom-1.5*Math.log2(Math.max(1,distance/center));
  // The zoom passed here includes the extra level of the half-size source.
  // Its companion street grid must stay below z13 to avoid duplicate roofs.
  if(zoom<12.5)return detail;
  // A z12 tile has streets but no roofs. Keep the first eight z13 tile
  // widths in Mercator units, extending to cover the center on big screens.
  if(distance>Math.max(1.8*center,8/2**13))return detail;
  // Don't flatten towers at the center when z14 heights are available.
  return Math.max(zoom>=14&&distance<=1.3*center?14:13,detail);
};
/** Only the stock style is managed. Nothing mutates a caller's style. */
export function bindWorld(map:Host,layer:TiltshiftLayer,source:WorldSource,labels=true,tiles?:string,cover?:string) {
  const layers=planetLayers();
  // The bundled GPU renderer can tint shaded walls separately. Balance
  // cool ambient light with the sun so upward-facing roofs stay neutral.
  // The WebGL host uses one light for both, set in worldStyle.
  if(layer.backend==='webgpu')map.setLight({
    anchor:'map',position:[1.3,308,39],color:'#ffe6ad',intensity:.38,
    'ambient-color':'#d6e3ff','ambient-intensity':.74
  });
  let live=false,scheduled=false,started=false,earlyBlocks=false;
  let retireTimer=0,edgeTimer=0,deadline=0;
  const show=(id:string,visible:boolean)=>{
    if(map.getLayer(id))map.setLayoutProperty(id,'visibility',visible?'visible':'none');
  };
  // OpenFreeMap's first building footprints are in z13. At 12.5 we
  // can get them with the streets by rounding to the nearest tile zoom.
  // Keep z14's individual roofs on their normal street-level schedule.
  const detail=()=>{
    if(source!==OPENFREEMAP)return;
    const vectors=map.getSource(planet),zoom=map.getZoom();
    if(!vectors)return;
    vectors.roundZoom=zoom>=12.5&&zoom<13;
    vectors.calculateTileZoom=zoom>=12?buildingZoom:undefined;
    // At 12–12.5 only the buildings need a finer grid. Isolate the
    // half-size tiles so they can't change line widths or label spacing.
    const early=live&&zoom>=12&&zoom<12.5;
    if(earlyBlocks===early)return;
    earlyBlocks=early;
    if(early&&!map.getSource(blocks)){
      map.addSource(blocks,{type:'vector',url:source,minzoom:13,maxzoom:13});
      const grid=map.getSource(blocks)!;
      grid.tileSize=256;
      grid.calculateTileZoom=buildingZoom;
    }
    for(const entry of layers){
      if((entry.type!=='fill'&&entry.type!=='fill-extrusion')||entry['source-layer']!=='building')continue;
      const id=entry.id+'-blocks';
      if(early&&!map.getLayer(id))map.addLayer({...entry,id,source:blocks},entry.id);
      else show(id,early);
    }
  };
  let request:AbortController|undefined;
  let retryAt=0;
  const startCover=()=>{
    if(!cover||request||map.getLayer(coverId)||performance.now()<retryAt||!nearUS(map))return;
    const {signal}=request=new AbortController();
    coverIndex(cover,signal).then(index=>{
      if(signal.aborted||!map.getLayer(layer.id))return;
      if(!map.getSource(coverId))map.addSource(coverId,{
        type:'raster',tiles:[cover+'{z}/{x}/{y}.png'],tileSize:index.tileSize,
        minzoom:index.minzoom,maxzoom:index.maxzoom,attribution:coverCredit(cover)
      });
      map.getSource<RasterTileSource>(coverId)!.hasTile=tile=>hasCover(index,tile.canonical);
      // National parks include deserts and bare rock. Their green boundary
      // fill stays underneath real cover, with water and roads on top.
      const before=['bk-river',layer.id+'-ink-start',layer.id].find(id=>map.getLayer(id));
      const night:Expr=['==',['global-state','bk-night'],true];
      map.addLayer({id:coverId,type:'raster',source:coverId,minzoom:5,
        layout:{visibility:live?'visible':'none'},
        paint:{
          'raster-fade-duration':180,
          'raster-opacity':['interpolate',['linear'],['zoom'],5,0,6.5,.78,10,.92],
          'raster-brightness-max':['case',night,.34,1],
          'raster-hue-rotate':['case',night,44,0]
        }},before);
    }).catch(error=>{
      retryAt=performance.now()+30000;
      if(!signal.aborted)console.warn('Land cover unavailable',error);
    }).finally(()=>{request=undefined;});
  };
  const sync=(settled=false)=>{
    scheduled=false;
    if(edgeTimer){clearTimeout(edgeTimer);edgeTimer=0;}
    if(!map.getLayer(layer.id))return;
    const need=!!(source||cover)&&!layer.covered&&map.getZoom()>=4.55;
    if(need&&retireTimer){clearTimeout(retireTimer);retireTimer=0;}
    if(!need)deadline=0;
    if(need===live){
      if(live)startCover();
      return;
    }
    // At steep pitches a few pixels along the horizon can pass in and
    // out of coverage in a single swipe. Keep the bundled map underneath.
    // Start vectors immediately if the opening reaches the inner viewport,
    // or after a short quiet period even if the finger is still down.
    // A long pan along the same border gets detail within one second.
    if(need&&!settled&&layer.city&&map.getZoom()>=11.7){
      const region=layer.catalog?.cities.find(r=>r.id===layer.city);
      if(region&&survey(map,[region],1/16)?.full){
        const now=performance.now();
        deadline||=now+1000;
        if(now<deadline){
          edgeTimer=window.setTimeout(()=>sync(true),Math.min(150,deadline-now));
          return;
        }
      }
    }
    deadline=0;
    // Keep the same style and decoded vectors on a brief reversal.
    // Once local ground covers the screen, a long swipe should no
    // longer keep the hidden world downloading in the background.
    if(!need){
      if(!retireTimer)retireTimer=window.setTimeout(()=>{
        retireTimer=0;
        if(!map.getLayer(layer.id)||(!layer.covered&&map.getZoom()>=4.55))return;
        if(layer.covered){
          // Coverage describes the survey footprint. It can become true
          // while the first local image is still on the wire.
          const {groundTiles,overview,pending}=layer.getStats();
          if(!groundTiles&&!overview){if(pending)queue();return;}
        }else if(map.isMoving()){queue();return;}
        live=false;
        detail();
        for(const entry of layers)show(entry.id,false);
        show(coverId,false);
      },800);
      return;
    }
    live=need;
    if(need&&source&&!map.getSource(planet)){
      addSigns(map);
      map.addSource(planet,typeof source==='string'?{type:'vector',url:source}:source!);
      const start=layer.id+'-ink-start';
      let before=map.getLayer(start)?start:layer.id;
      for(const entry of layers){
        if(entry.id==='bk-houses')before=layer.id;
        map.addLayer(entry,before);
        if(entry.type==='symbol'&&!labels)show(entry.id,false);
      }
    } else {
      for(const entry of layers)show(entry.id,live&&(entry.type!=='symbol'||labels));
    }
    detail();
    if(map.getLayer(coverId))show(coverId,true);
    else startCover();
  };
  const queue=()=>{if(started&&!scheduled){scheduled=true;queueMicrotask(sync);}};
  const names=(event?:Event)=>{
    if(event)labels=(event as CustomEvent<boolean>).detail;
    for(const id of ['bk-countries','bk-cities'])show(id,labels);
    for(const entry of layers)if(entry.type==='symbol')show(entry.id,live&&labels);
  };
  const recolor=()=>{
    if(!map.getLayer('bk-sea'))return;
    map.setGlobalStateProperty('bk-night',layer.getTheme()==='night');
    map.setSky(sky(layer.getTheme()));
    map.getSource<RasterTileSource>(relief)?.setTiles([reliefURL(tiles,layer.getTheme())]);
  };
  layer.addEventListener('coverage',queue);
  layer.addEventListener('labels',names);
  layer.addEventListener('theme',recolor);
  map.on('zoom',detail);
  map.on('move',queue);
  map.on('remove',()=>{
    request?.abort();
    clearTimeout(edgeTimer);
    clearTimeout(retireTimer);
    map.off('move',queue);
    map.off('zoom',detail);
    layer.removeEventListener('coverage',queue);
    layer.removeEventListener('labels',names);
    layer.removeEventListener('theme',recolor);
  });
  if(!labels)names();
  return ()=>{started=true;sync();};
}
