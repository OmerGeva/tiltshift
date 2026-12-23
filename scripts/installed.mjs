import {readFile} from 'node:fs/promises'
import {join} from 'node:path'

const json=async path=>JSON.parse(await readFile(path,'utf8'))

/** The site ships libraries straight from node_modules. A checkout that has
 * not installed since the lockfile changed would put an old one live. */
export async function checkInstalled(root='.') {
  const {packages}=await json(join(root,'package-lock.json'))
  const wrong=await Promise.all(Object.entries(packages).map(async([path,want])=>{
    if(!path.startsWith('node_modules/')||want.link)return
    const found=await json(join(root,path,'package.json')).catch(error=>{
      if(error.code!=='ENOENT')throw error
    })
    // Other platforms' binaries are in the lockfile but not on disk.
    if(found?found.version===want.version:want.optional||want.devOptional||want.peer)return
    return `  ${path.slice(13)} ${want.version}, installed: ${found?.version??'none'}`
  }))
  const lines=wrong.filter(Boolean)
  if(lines.length)throw Error('The installed libraries do not match package-lock.json. Run npm ci, then try again.\n'+lines.join('\n'))
}
