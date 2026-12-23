// Sample the DOM when the controls resize, including attribution expansion,
// orientation changes and hidden sheets. No layout reads on camera moves.
export function labelAreas(container,selector,changed){
  let areas
  const observer=new ResizeObserver(read)
  function read(){
    const box=container.getBoundingClientRect()
    const next=[]
    for(const node of document.querySelectorAll(selector)){
      const {left,top,width,height}=node.getBoundingClientRect()
      if(width&&height)next.push({x:left-box.left,y:top-box.top,width,height})
    }
    if(areas&&next.length===areas.length&&next.every((a,i)=>a.x===areas[i].x&&a.y===areas[i].y&&
        a.width===areas[i].width&&a.height===areas[i].height))return
    const notify=!!areas
    areas=next
    if(notify)changed()
  }
  function refresh(){
    observer.disconnect()
    observer.observe(container)
    for(const node of document.querySelectorAll(selector))observer.observe(node)
    read()
  }
  window.addEventListener('resize',read)
  refresh()
  return {get areas(){return areas},refresh,remove(){
    observer.disconnect()
    window.removeEventListener('resize',read)
  }}
}
