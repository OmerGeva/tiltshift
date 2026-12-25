// What search engines read. See docs/integration/search.md.
export const site='https://tiltshiftmaps.com'

// Lots outside the city packs can be private homes. One is only listed in
// search results once it is named here.
const publicLots=new Set(['jackson-hole','ann-arbor-burton','hualalai','paris-eiffel-tower'])
export const listedLot=id=>publicLots.has(id)

export const escape=value=>value.replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;')

/** The one address for a city or a place, whatever camera or theme a link has. */
export const mapLink=(city,place)=>site+'/map?'+new URLSearchParams({city:city.id,...place?{place:place.id}:{}})

// A building with a record has a page of its own, which is the one to find.
export const pagePath=(city,place)=>'/buildings/'+city.id+'/'+place.id
export const pageLink=(city,place)=>place?.record?site+pagePath(city,place):mapLink(city,place)

export const description=(city,place)=>place?
  // A city's map can reach past its limits, so do not say a place is in it.
  `3D model of ${place.name}${place.license==='MIT'?', free and open source under the MIT license':''}. Turn, tilt and zoom it on Tiltshift’s ${city.name} map, by day or night.`:
  `Explore ${city.name} in 3D. An interactive, open-source map of its buildings, streets and landmarks that runs in your browser.`

const repo='https://github.com/tiltshift-maps/tiltshift/'
// The license covers Tiltshift's model. Its page lists the terms of its data.
const model=(city,place,url,image,file)=>({'@type':'3DModel',name:'3D model of '+place.name,url,image,about:{'@id':url+'#place'},
  isAccessibleForFree:true,creator:{'@type':'Organization',name:'Tiltshift',url:site+'/'},
  ...place.license==='MIT'?{license:repo+'blob/main/LICENSE'}:{},
  ...place.source?{isBasedOn:repo+'tree/main/'+place.source}:{},
  ...file?{contentUrl:file}:{}})

/** Schema.org facts for a city, a place or a building's own page. Only what the catalog knows for certain. */
export function facts(city,place,image,file){
  const url=pageLink(city,place),area={'@type':'Place',name:city.name,url:mapLink(city)}
  const spot=place?{'@type':'Place','@id':url+'#place',name:place.name,url,image,hasMap:mapLink(city,place),
    geo:{'@type':'GeoCoordinates',latitude:place.center[1],longitude:place.center[0]}}:{...area,image,hasMap:url}
  const trail=[['Tiltshift',site+'/'],[city.name,area.url],...place?[[place.name,url]]:[]]
  return {'@context':'https://schema.org','@graph':[spot,...place?[model(city,place,url,image,file)]:[],{'@type':'BreadcrumbList',
    itemListElement:trail.map(([name,item],i)=>({'@type':'ListItem',position:i+1,name,item}))}]}
}
// A name with a closing tag in it must not end the script.
export const script=data=>'<script type="application/ld+json">'+JSON.stringify(data).replaceAll('<','\\u003c')+'</script>'

const listed=cities=>cities.filter(c=>c.listed!==false)
const pages=['/','/home/sdk/','/home/license/','/home/faq/','/navigation']

/** Every page worth finding, with a picture for each place. */
export function sitemap(cities){
  const entry=(url,image)=>'<url><loc>'+escape(url)+'</loc>'+
    (image?'<image:image><image:loc>'+escape(site+image)+'</image:loc></image:image>':'')+'</url>'
  const picture=(city,p)=>p.portrait?`/home/license/portraits/${city.id}/${p.id}-day.webp`:
    p.still?`/share/${city.id}/${p.id}-day.jpg`:undefined
  return ['<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">',
    ...pages.map(path=>entry(site+path)),
    ...listed(cities).flatMap(city=>[entry(mapLink(city)),...city.places.map(p=>entry(pageLink(city,p),picture(city,p)))]),
    '</urlset>',''].join('\n')
}

/** Plain links to every place, for readers and crawlers without scripts. */
export const directory=cities=>'<noscript>'+listed(cities).map(city=>
  `\n<h2><a href="${escape(mapLink(city).slice(site.length))}">${escape(city.name)}</a></h2>\n<ul>`+
  city.places.map(p=>`<li><a href="${escape(pageLink(city,p).slice(site.length))}">${escape(p.name)}</a></li>`).join('')+'</ul>').join('')+'\n</noscript>'
