// What to look for, when to ask, and how to order it. No page in here, so the
// Worker and the tests use the same rules as the search bar.
const words={street:'st',avenue:'ave',av:'ave',boulevard:'blvd',road:'rd',place:'pl',square:'sq',drive:'dr',parkway:'pkwy',
  lane:'ln',court:'ct',terrace:'ter',plaza:'plz',highway:'hwy',north:'n',south:'s',east:'e',west:'w',
  northwest:'nw',northeast:'ne',southwest:'sw',southeast:'se',first:'1st',second:'2nd',third:'3rd',fourth:'4th',fifth:'5th',
  sixth:'6th',seventh:'7th',eighth:'8th',ninth:'9th',tenth:'10th',saint:'st'}

export const tidy=text=>text.normalize('NFC').toLowerCase().replace(/[\u0000-\u001f]+/g,' ').replace(/\s+/g,' ').trim()
const split=text=>text.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()
  .replace(/['’.]/g,'').replace(/(\d)-(?=\d)/g,'$1').split(/[^\p{L}\p{N}]+/u).filter(w=>w&&w!=='and')
const brief=w=>words[w]??w
/** Words to compare. "Fifth Avenue" and "5th Ave." come out the same. */
export const terms=text=>split(text).map(brief)
// Somebody halfway through "East" has typed neither "east" nor "e".
const forms=text=>[...new Set(split(text).flatMap(w=>[w,brief(w)]))]
const starts=(have,w)=>have.some(h=>h.startsWith(w)||h===brief(w))

const numbered=/^\d[\d-]*[a-z]?(?=\s|$)/
/** A number alone fits thousands of streets. Wait for some of the street. */
export function worthAsking(text){
  // A ZIP code is a place of its own.
  if(/^\d{5}$/.test(text))return true
  const number=numbered.exec(text)?.[0]
  // Tokyo is two letters at home.
  if(number===undefined)return text.replace(/[^\p{L}\p{N}]/gu,'').length>2||/[\u3040-\u9fff\uac00-\ud7af]{2}/.test(text)
  return text.slice(number.length).trim().length>1
}
export const needsStreet=text=>numbered.test(text)&&!worthAsking(text)

/** Fast typists get one request at the end. Slow ones don't sit through a
 * pause made for somebody else. `pace` is their usual time between keys. */
export function pauseFor(text,{pace=180,answered=false}={}){
  // A landmark on this page already fits, so an address is less likely.
  if(answered&&!numbered.test(text))return 600
  const wait=Math.min(320,Math.max(140,pace*1.5))
  // The end of a word is a better place to ask than the middle of one.
  return Math.round(/\s$/.test(text)?wait*.6:wait)
}
export function nextPace(pace,gap){
  return gap>1000?pace:pace*.7+Math.max(40,gap)*.3
}

/** True if every typed word starts a word of the suggestion. */
export function fits(text,item){
  const have=item.forms??=forms(item.title+' '+item.detail)
  return split(text).every(w=>starts(have,w))
}
function near(a,b){
  // One wrong, missing, extra or swapped letter in the part typed so far.
  let i=0
  while(i<a.length&&a[i]===b[i])i++
  const same=(x,y)=>b.slice(y).startsWith(a.slice(x))
  return same(i+1,i+1)||same(i+1,i)||same(i,i+1)||a[i]===b[i+1]&&a[i+1]===b[i]&&same(i+2,i+2)
}
export function indexPlaces(cities){
  return cities.flatMap(city=>city.places.filter(p=>p.group!=='detail').map((p,order)=>{
    const list=split(p.name)
    return {kind:'landmark',title:p.name,detail:city.name,city:city.id,id:p.id,center:p.center,
      order,words:forms(p.name),line:list.map(brief).join(' '),raw:list.join(' '),initials:list.map(w=>w[0]).join('')}
  }))
}
/** Landmarks for each key press, from the catalog that the map already has. */
export function matchPlaces(index,text,city,limit=4){
  const typed=split(text)
  if(!typed.length)return []
  const raw=typed.join(' '),line=typed.map(brief).join(' '),scored=[]
  for(const p of index){
    let score=0
    if(p.line===line)score=100
    else if(p.raw.startsWith(raw)||p.line.startsWith(line))score=80
    else if(typed.every(w=>starts(p.words,w)))score=typed[0].length>1?60:0
    else if(typed.length===1&&raw.length>2&&p.initials.startsWith(raw))score=50
    if(score)scored.push([score+(p.city===city?15:0)-p.order/1000,p])
  }
  // Only forgive a typo if nothing fits as written.
  if(!scored.length&&!/^\d/.test(line))for(const p of index)
    if(typed.every(w=>starts(p.words,w)||w.length>3&&p.words.some(h=>h[0]===w[0]&&near(w,h))))
      scored.push([20+(p.city===city?15:0)-p.order/1000,p])
  return scored.sort((a,b)=>b[0]-a[0]).slice(0,limit).map(s=>s[1])
}
/** Is one of these clearly what somebody means? */
export const settled=(list,text)=>text.length>3&&!!list[0]&&(list[0].raw.startsWith(split(text).join(' '))||list[0].line.startsWith(terms(text).join(' ')))
