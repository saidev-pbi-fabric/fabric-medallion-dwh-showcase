// Check both local builds in Edge and save six round 2 screenshots.
// Requires installed dependencies, Edge and a completed npm run build. Run npm run check:edge.
import { preview } from 'vite'
import { chromium } from 'playwright-core'
import { strict as assert } from 'node:assert'
import { pathToFileURL } from 'node:url'
const screenshots = []
const server = await preview({preview:{host:'127.0.0.1',port:0},logLevel:'error'})
let browser
try {
  browser = await chromium.launch({channel:'msedge',headless:true})
  for (const [name,url] of [['Mockup',pathToFileURL('mockup.html').href],['App',server.resolvedUrls.local[0]]]) {
    const reference = new Map()
    for (const reducedMotion of ['reduce','no-preference']) {
      const reduced = reducedMotion === 'reduce'
      const page = await browser.newPage({viewport:{width:1366,height:768}, reducedMotion})
      const errors = []
      page.setDefaultTimeout(5000)
      page.on('pageerror',err => errors.push(err.message))
      page.on('console',msg => { if (msg.type() === 'error') errors.push(msg.text()) })
      await page.route('**/*',route => {
        const target = route.request().url()
        if (target === url || target.startsWith('data:') ||
            (name === 'App' && new URL(target).origin === new URL(url).origin)) return route.continue()
        errors.push('Unexpected request')
        return route.abort()
      })
      await page.goto(url)
      assert.deepEqual(errors,[])
      await page.locator('.links path[aria-pressed=true]').waitFor({state:'attached'})
      await page.evaluate(() => document.fonts.ready)
      const shot = async step => {
        const file = 'round2-' + step + '.png'
        await page.screenshot({path:'../../docs/proofs/bundle-explorer/' + file,fullPage:true})
        screenshots.push(file)
      }
      // Read reduced motion without waiting for a transition or retrying assertions.
      async function check(step, pair, buyers, capture = false) {
        if (!reduced) await page.waitForTimeout(step === 'default' ? 700 : 550)
        const state = await page.evaluate(() => {
          const all = selector => Array.from(document.querySelectorAll(selector))
          const labels = selector => all(selector).map(el => el.getAttribute('aria-label'))
          return {
            heading:parseFloat(getComputedStyle(document.querySelector('h1')).fontSize),
            overflow:document.documentElement.scrollWidth > innerWidth,
            tab:document.querySelector('[role=tab][aria-selected=true]').textContent,
            ribbons:labels('.links path[aria-pressed=true]'),
            cells:labels('tbody button[aria-pressed=true]'),
            grid:document.querySelector('tbody').textContent,
            paths:all('.links path').map(el => el.getAttribute('d')),
            totals:all('dd').map(el => el.textContent),
            scope:document.querySelector('.scope').textContent,
            panels:all('article').map(el => el.textContent),
            rings:all('.rate').map(el => el.getAttribute('d'))
          }
        })
        assert(state.heading <= 20 && !state.overflow,step)
        assert.equal(state.tab,step === 'grid-tab' ? 'Grid' : 'Flow')
        assert.equal(state.cells.length,1)
        assert.deepEqual(state.ribbons,state.cells)
        assert(state.cells[0].startsWith(pair + ' Bikes + Helmets,'))
        assert(state.panels[0].startsWith(pair + ' + Helmets'))
        assert.equal(state.totals.at(-1),buyers)
        assert.equal(state.panels.length,step === 'compare' ? 2 : 1)
        if (reduced) reference.set(step,state)
        else assert.deepEqual(state,reference.get(step),step + ' differs across motion modes')
        if (capture && reduced && name === 'App') await shot(step)
        return state
      }
      const initial = await check('default','Touring','12,521',true)
      assert(initial.cells[0].endsWith('41.1%'))
      // Find an exposed point on the curved ribbon, away from overlapping paths.
      const road = page.locator('.links path[aria-label^="Road Bikes + Helmets,"]')
      const point = await road.evaluate(el => {
        const box = el.getBoundingClientRect()
        for (let x = box.left+10; x < box.right; x += 8)
          for (let y = box.top+2; y < box.bottom; y += 2)
            if (document.elementFromPoint(x,y) === el) return {x,y}
        throw Error('Road ribbon has no clickable point')
      })
      await page.mouse.click(point.x,point.y)
      await page.mouse.move(0,0)
      const selected = await check('ribbon-selected','Road','12,521',true)
      assert(selected.cells[0].endsWith('32.9%'))
      await page.getByRole('tab',{name:'Grid'}).click()
      await page.getByRole('button',{name:/Touring Bikes \+ Helmets/}).click()
      await check('grid-tab','Touring','12,521',true)
      await page.getByRole('tab',{name:'Flow'}).click()
      const year = page.locator('[name=year]')
      await year.selectOption('2012')
      const earlier = await check('year','Touring','3,225')
      assert.match(earlier.scope,/2012/)
      // Start the timers inside the change event so screenshot latency cannot shift the samples.
      await year.evaluate(el => el.addEventListener('change',() => {
        const ribbon = document.querySelector('.links path[aria-pressed=true]')
        window.samples = [50,120,500].map(ms => new Promise(resolve =>
          setTimeout(() => resolve(ribbon.getAttribute('d')),ms)))
      },{once:true}))
      await year.selectOption('2013')
      if (reduced) await check('restored','Touring','12,521')
      if (!reduced && name === 'App') {
        await page.evaluate(() => window.samples[1])
        await shot('mid-transition')
      }
      const [early,mid,end] = await page.evaluate(() => Promise.all(window.samples))
      assert(end && early && mid)
      if (reduced) assert.equal(early,end)
      else {
        assert.notEqual(early,end)
        assert.notEqual(mid,end)
        await check('restored','Touring','12,521')
      }
      assert.equal(end,reference.get('restored').paths.at(-1))
      await page.selectOption('[name=country]','Australia')
      const country = await check('country','Touring','1,641',true)
      assert.match(country.scope,/2013.*Australia/)
      assert.equal(await page.locator('article b').first().innerText(),'48')
      const compare = page.getByRole('checkbox')
      await compare.check()
      const both = await check('compare','Touring','1,641',true)
      assert.match(both.panels[1],/Add-on only.*283 of 1,234/)
      await compare.uncheck()
      assert.deepEqual(await check('single','Touring','1,641'),country)
      assert.deepEqual(errors,[])
      console.log(name,reducedMotion,'PASS at 1366px, h1',initial.heading+'px, no overflow or errors')
      console.log('PASS ribbon and panel, Grid cell, Year, Country, Compare on/off')
      console.log(reduced ? 'PASS immediate state, stable path' : 'PASS path changes from 50 to 500 ms, final states match')
      await page.close()
    }
  }
  assert.equal(screenshots.length,6)
  console.log(screenshots.join(', '))
} finally {
  try { await browser?.close() } finally { await server.close() }
}
