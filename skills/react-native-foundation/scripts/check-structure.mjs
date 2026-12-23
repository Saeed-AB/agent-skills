import { existsSync, readdirSync, readFileSync } from 'node:fs'
import { join } from 'node:path'

const files = new Set()
function walk(dir) {
  if (!existsSync(dir)) return
  for (const item of readdirSync(dir, {withFileTypes:true})) {
    if (item.isSymbolicLink() || /^(node_modules|dist|build|coverage|__tests__|\.expo)$/.test(item.name)) continue
    const path = join(dir,item.name)
    if (item.isDirectory()) walk(path)
    else if (/\.[jt]sx?$/.test(path) && !/\.(test|spec|d)\.[jt]sx?$/.test(path)) files.add(path)
  }
}
for (const dir of ['app','src','components','features','screens','hooks','services']) walk(dir)
for (const name of readdirSync('.')) if (/^App\.[jt]sx?$/.test(name)) files.add(name)
let entry = false
function fail(message) {
  console.error(message)
  process.exitCode = 1
}
for (const path of files) {
  const name = path.replaceAll('\\','/')
  const root = /^(App|(?:src\/)?app\/_layout)\.[jt]sx?$/.test(name)
  entry ||= root
  const lines = readFileSync(path,'utf8').split(/\r?\n/).filter(s=>s.trim()).length
  const budget = root ? 100 : 300
  if (lines > budget) fail(name+' has '+lines+' nonblank lines (max '+budget+'). Extract feature components and logic.')
}
if (!entry) fail('No App or root layout found. Check mobile package root and entry convention.')
if (!process.exitCode) console.log('Structure budgets passed for '+files.size+' source files.')
