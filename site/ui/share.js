// Serialize CSS pixels, not the size of the GPU backing store. The latter
// varies with device scale and the renderer's mobile resolution budget.
export function viewport(search){
  const el=document.getElementById('map')
  search.set('size',el.clientWidth+'x'+el.clientHeight)
}

function capture(map){
  return new Promise((resolve,reject)=>{
    // Read before the browser discards the WebGL drawing buffer.
    map.once('render',()=>{
      try{
        const source=map.getCanvas(),labels=document.querySelector('.tiltshift-labels')
        const out=document.createElement('canvas'),ctx=out.getContext('2d')
        const scale=Math.min(1,2048/Math.max(source.width,source.height))
        out.width=Math.round(source.width*scale)
        out.height=Math.round(source.height*scale)
        for(const canvas of [source,labels])if(canvas)ctx.drawImage(canvas,0,0,out.width,out.height)
        out.toBlob(blob=>blob?resolve(blob):reject(Error('Capture failed')),'image/jpeg',.88)
      }catch(error){reject(error)}
    })
    map.triggerRepaint()
  })
}

export function enableShare(map,blocked,notify){
  const button=document.getElementById('share')
  button.disabled=false
  button.onclick=async()=>{
    if(blocked())return notify('Stop tracking or the tram ride and choose a place before sharing.')
    if(map.isMoving())return notify('Wait for the map to stop, then share.')
    const url=new URL(location.href)
    const link=async()=>{
      if(!url.searchParams.has('view'))return url.href
      await map.tiltshift.whenIdle()
      if(blocked()||map.isMoving()||url.href!==location.href)throw Error('View changed')
      const blob=await capture(map)
      if(blocked()||url.href!==location.href)throw Error('View changed')
      try{
        const r=await fetch('/snapshot'+url.search,{method:'POST',body:blob,signal:AbortSignal.timeout(5500)})
        if(r.ok)url.searchParams.set('shot',(await r.json()).id)
      }catch{/* A shareable camera URL is still useful without a capture. */}
      return url.href
    }
    button.disabled=true
    try{
      const pending=link()
      // Safari needs clipboard.write inside the original user gesture.
      if(navigator.clipboard?.write&&window.ClipboardItem){
        await navigator.clipboard.write([new ClipboardItem({'text/plain':pending.then(text=>new Blob([text],{type:'text/plain'}))})])
      }else await navigator.clipboard.writeText(await pending)
      notify(url.searchParams.has('view')&&!url.searchParams.has('shot')?'Link copied without a screenshot':'Map link copied')
    }catch{notify('Couldn’t copy. Try again or copy the address bar.')}
    finally{button.disabled=false}
  }
}
