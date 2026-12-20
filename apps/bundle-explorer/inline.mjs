// After Vite builds, npm run build writes a self-contained mockup.html with local fonts and D3.
import { readFileSync, writeFileSync } from 'node:fs'

const read = file => readFileSync('dist/' + file, 'utf8')
const page = read('index.html')
  .replace(/<script [^>]*src="\/(assets\/[^"]+)"[^>]*><\/script>/,
    (_,file) => '<script type="module">' + read(file).replaceAll('</script', '<\\/script') + '</script>')
  .replace(/<link [^>]*href="\/(assets\/[^"]+)"[^>]*>/,
    (_,file) => '<style>' + read(file) + '</style>')
if (page.includes('"/assets/') || !page.includes('<style>')) throw Error('Incomplete offline page')
writeFileSync('mockup.html', page)
