// The map keeps the exact camera position in its address, and some links repeat
// it. That can be somebody's home, so only these parts of a query are kept.
const kept=/^(city|place|example|utm_\w+|gclid|fbclid|msclkid|ref)$/

export function address(text){
  // Clicks report links as they are written in the page.
  if(/^[./?#]\S*$/.test(text))return text.replace(/[?#].*/,'')
  let url
  try{url=new URL(text)}catch{return text}
  if(!/^https?:$/.test(url.protocol))return text
  for(const name of [...url.searchParams.keys()])if(!kept.test(name))url.searchParams.delete(name)
  url.hash=''
  return url.href
}
function walk(value,key){
  if(typeof value==='string')return key==='$elements_chain'?value.replace(/\?[^"\s]*/g,''):address(value)
  if(Array.isArray(value))return value.map(v=>walk(v))
  if(value&&Object.getPrototypeOf(value)===Object.prototype)
    return Object.fromEntries(Object.entries(value).map(([k,v])=>[k,walk(v,k)]))
  return value
}
/** Take private parts out of an event just before it is sent. */
export function clean(event){
  if(!event)return event
  const next={...event}
  for(const part of ['properties','$set','$set_once'])if(event[part])next[part]=walk(event[part])
  return next
}
