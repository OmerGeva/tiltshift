// The share Worker only needs to know which survey cells cover a camera.
export const coveredValue=value=>value>95

export function coveredCell(coverage,cell){
  if(!coverage.runs)return coveredValue(atob(coverage.values).charCodeAt(cell))
  // Runs are alternating start and end positions, with the end excluded.
  const {runs}=coverage
  let lo=0,hi=runs.length
  while(lo<hi){
    const mid=Math.floor((lo+hi)/2)
    if(runs[mid]<=cell)lo=mid+1
    else hi=mid
  }
  return lo%2===1
}

export function compactCoverage({width,height,values}){
  const cells=atob(values),runs=[]
  if(cells.length!==width*height)throw Error('Unexpected coverage grid size')
  let covered=false
  for(let i=0;i<cells.length;i++){
    const next=coveredValue(cells.charCodeAt(i))
    if(next!==covered){runs.push(i);covered=next}
  }
  if(covered)runs.push(cells.length)
  return {width,height,runs}
}
