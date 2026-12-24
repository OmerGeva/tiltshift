// Ask visitors from Europe before anything is counted or stored. Until they
// accept there is no cookie, no visitor ID and no event.
const key='bk-visits',near='bk-ask'
const read=(store,name)=>{try{return store().getItem(name)}catch{return null}}
const write=(store,name,value)=>{try{store().setItem(name,value)}catch{}}
const local=()=>localStorage,session=()=>sessionStorage

/** Remove what an earlier yes left behind. */
function forget(){
  const old=/^(__)?ph_/
  try{for(const name of Object.keys(localStorage))if(old.test(name))localStorage.removeItem(name)}catch{}
  try{for(const name of Object.keys(sessionStorage))if(old.test(name))sessionStorage.removeItem(name)}catch{}
  const host=location.hostname.replace(/^www\./,'')
  for(const item of document.cookie.split('; ')){
    const name=item.split('=')[0]
    if(!old.test(name))continue
    for(const domain of ['','; domain=.'+host])document.cookie=name+'=; max-age=0; path=/'+domain
  }
}
/** Whether this visitor is somewhere that needs a question first. */
async function mustAsk(){
  const known=read(session,near)
  if(known)return known==='yes'
  try{
    const answer=await fetch('/hello/region')
    if(!answer.ok)return true
    const {ask}=await answer.json()
    write(session,near,ask===false?'no':'yes')
    return ask!==false
  }catch{return true}
}
const look=`
:host{all:initial;position:fixed;z-index:1000;right:calc(16px + env(safe-area-inset-right));
  bottom:var(--bottom,calc(16px + env(safe-area-inset-bottom)));color-scheme:light}
section{box-sizing:border-box;width:296px;max-width:calc(100vw - 32px);padding:16px;border-radius:18px;background:#fff;color:#212635;
  box-shadow:0 0 0 1px #0b14350f,0 1px 5px #0b143513,0 9px 28px #020e281d;
  font:14px/1.45 Geist,-apple-system,BlinkMacSystemFont,"Helvetica Neue",sans-serif;letter-spacing:-.01em}
p{margin:0 0 13px}
div{display:grid;grid-template-columns:1fr 1fr;gap:8px}
button{height:38px;border:0;border-radius:12px;background:#eef1f5;color:inherit;font:inherit;font-weight:550;cursor:pointer;touch-action:manipulation}
button:hover{background:#e2e7ee}
button:focus-visible{outline:2px solid #0b57a4;outline-offset:2px}
@media(prefers-reduced-motion:no-preference){section{animation:in .25s ease-out}@keyframes in{from{opacity:0;transform:translateY(8px)}}}
`
let open
function question(done){
  open?.remove()
  const host=open=document.createElement('div'),root=host.attachShadow({mode:'open'})
  host.id='cookie-question'
  root.innerHTML='<style>'+look+'</style><section role="region" aria-label="Cookies"><p>Can we use a cookie to count visits and see which places are popular?</p>'+
    '<div><button type="button" id="no">No thanks</button><button type="button" id="yes">Accept</button></div></section>'
  for(const id of ['no','yes'])root.getElementById(id).onclick=()=>{
    host.remove()
    write(local,key,id)
    done(id==='yes')
  }
  document.body.append(host)
  // The map and the drive have a bar at the bottom. Stay clear of it.
  const bar=document.querySelector('body>nav')
  if(bar){
    const place=()=>{
      host.style.bottom=''
      const a=bar.getBoundingClientRect(),b=host.getBoundingClientRect()
      if(a.height&&a.right>b.left&&a.left<b.right&&a.bottom>b.top&&a.top<b.bottom)host.style.bottom=innerHeight-a.top+10+'px'
    }
    const watch=new ResizeObserver(()=>{if(host.isConnected)place();else watch.disconnect()})
    for(const node of [bar,document.documentElement])watch.observe(node)
    place()
  }
  return root
}
/** Call start once counting is allowed. stop ends it after a change of mind. */
export async function consent(start,stop){
  let running=false,choice=read(local,key)
  const begin=()=>{if(!running){running=true;start()}}
  const decide=yes=>{
    if(yes)return begin()
    // The library saves its state as a page closes, so clear up after that.
    if(running){stop();location.reload()}
    else forget()
  }
  if(choice==='yes')begin()
  else if(choice==='no')forget()
  else if(!await mustAsk())return begin()
  if(document.readyState==='loading')await new Promise(done=>addEventListener('DOMContentLoaded',done,{once:true}))
  if(!choice)question(decide)
  const links=document.querySelector('footer nav')
  if(!links)return
  const again=document.createElement('a')
  again.href='#cookies';again.textContent='Cookie settings'
  again.onclick=e=>{e.preventDefault();question(decide).getElementById('no').focus()}
  links.append(again)
}
