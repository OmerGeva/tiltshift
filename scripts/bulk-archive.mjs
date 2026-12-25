// Run in the integration worktree after bulk-stage. Publish only to the
// content-addressed staging prefix. Never update a live tile pin or registry.
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {mkdir, mkdtemp, readFile, rm, writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join, resolve} from 'node:path'
import {put} from './r2.mjs'

const folder = process.argv[2]
if (!folder || process.argv.length !== 3) throw Error('Usage: node scripts/bulk-archive.mjs <stage>')
const stage = resolve(folder)
const plan = JSON.parse(await readFile(join(stage, 'bulk.json')))
const rev = ref => execFileSync('git', ['rev-parse', ref], {encoding:'utf8'}).trim()
if (plan.head !== rev('HEAD') || plan.base !== rev('origin/main')) throw Error('Refresh the release branch and rebuild the stage')
const work = await mkdtemp(join(tmpdir(), 'bulk-archive-'))
try {
  const archive = join(work, 'stage.tgz')
  execFileSync('tar', ['-czf', archive, '-C', stage, 'bulk.json', 'lots', 'tiles', 'review'], {env:{...process.env,COPYFILE_DISABLE:'1'}})
  // Validate the actual packaged files before publication.
  const unpacked = join(work, 'unpacked')
  await mkdir(unpacked)
  execFileSync('tar', ['-xzf', archive, '-C', unpacked])
  execFileSync(process.execPath, ['scripts/bulk-stage.mjs', '--verify', '--out', unpacked], {stdio:'inherit'})
  const bytes = await readFile(archive)
  const sha256 = createHash('sha256').update(bytes).digest('hex')
  const key = 'staging/bulk/' + sha256 + '.tgz'
  const url = new URL(key, process.env.TILTSHIFT_TILES_URL || 'https://tiles.tiltshiftmaps.com/').href
  await put(key, bytes, 'application/gzip', 'public,max-age=31536000,immutable')
  const response = await fetch(url, {signal:AbortSignal.timeout(300000)})
  if (!response.ok) throw Error('Stage readback failed: HTTP ' + response.status)
  const check = createHash('sha256')
  for await (const chunk of response.body) check.update(chunk)
  if (check.digest('hex') !== sha256) throw Error('Remote archive checksum mismatch')
  const receipt = {head:plan.head, base:plan.base, assets:plan.assets, sha256, bytes:bytes.length, url}
  await writeFile(stage + '.archive.json', JSON.stringify(receipt, null, 2) + '\n')
  console.log(JSON.stringify(receipt, null, 2))
} finally {
  await rm(work, {recursive:true, force:true})
}
