import {readFile} from 'node:fs/promises'

// The same summary goes into a commit message and a pull request title.
export function releaseNames(models){
  const names=models.map(m=>m[1]).join(', ')
  return names.length<=200?names:models.length+' models'
}

const built=path=>readFile('.cache/site'+path,'utf8')

/** Verify one deployment. A retry checks all the records again, since two
 * successive attempts may have reached different versions of the site. */
export async function liveRelease(models,{id,code,text,local=built,lots=[],complete=false,onMismatch}){
  const [map,script]=await Promise.all([text('/map'),text('/instant/chunk.js')])
  let matches=true
  const mismatch=path=>{matches=false;onMismatch?.(path)}
  if(!map.includes(id))mismatch('/map')
  if(script!==code)mismatch('/instant/chunk.js')
  if(!matches&&!complete)return false
  if(lots.length){
    const directory='/ui/lots.json'
    const [actual,want]=await Promise.all([text(directory),local(directory)])
    if(actual!==want)mismatch(directory)
    if(!matches&&!complete)return false
  }

  // A district can have thousands of records. Limit both open files and
  // connections, and stop taking new work as soon as one record is stale.
  const queue=models.values()
  async function check(){
    for(const model of queue){
      if(!matches&&!complete)return
      const path='/home/license/records/'+model.join('/')+'.json'
      const [actual,want]=await Promise.all([text(path),local(path)])
      if(actual!==want)mismatch(path)
    }
  }
  await Promise.all(Array.from({length:Math.min(12,models.length)},check))
  return matches
}
