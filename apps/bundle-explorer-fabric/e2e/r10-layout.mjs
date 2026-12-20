// Check the in-memory explorer in Edge. Requires installed Vite, Playwright and Edge.
// Run: node e2e/r10-layout.mjs from the app root. Expected: measurements and passing assertions.
import { createRequire } from 'node:module'
import assert from 'node:assert/strict'
import { createServer } from 'vite'
const require = createRequire(import.meta.url)
const { chromium } = require('../../bundle-explorer/node_modules/playwright-core')
const server = await createServer({configFile:false,server:{host:'127.0.0.1',port:5197,strictPort:true}})
await server.listen()
let browser
try {
  browser = await chromium.launch({channel:'msedge',headless:true})
  for (const width of [1366,1024,390]) {
    const page = await browser.newPage({viewport:{width,height:900},reducedMotion:'reduce'})
    await page.goto('http://127.0.0.1:5197/e2e/r10-layout.html')
    await page.locator('main[aria-busy=false]').waitFor()
    assert.deepEqual(await page.locator('[role=radio]').allTextContents(),['90 days','180 days'])
    assert.equal(await page.locator('[role=radio][aria-checked=true]').textContent(),'180 days')
    assert.equal(await page.locator('.note').isVisible(),false)
    assert.equal(await page.locator('.funnel .stage').count(),3)
    assert.equal(await page.locator('.evidence-explanation').isVisible(),true)
    assert.equal(await page.locator('.history .stage').count(),2)
    const stageLabels = await page.locator('.funnel .stage span').allTextContents()
    assert.equal(stageLabels.length, 3)
    assert.equal(stageLabels.filter(label => label.includes('full 180 days')).length, 1)
    assert.equal(stageLabels.filter(label => label.includes('Came back')).length, 1)
    await page.locator('#grid-tab').click()
    await page.getByRole('button',{name:/Mountain Bikes \+ Helmets/}).click()
    await page.locator('.toggle input').check()
    assert.deepEqual(await page.locator('.flow article h3').allTextContents(),['Mountain + Helmets','Add-on only'])
    assert.equal(await page.locator('.funnel article').count(),2)
    assert.match(await page.locator('.funnel article').first().locator('.stage').nth(1).innerText(),/Small group/ )
    const eligible = await page.locator('.funnel article').first().locator('.stage').nth(1).locator('b').innerText()
    const evidenceText = await page.locator('.views > section').nth(1).innerText() + ' ' + await page.locator('.evidence-row').innerText()
    assert.equal(evidenceText.split(/\D+/).filter(value => value === eligible.replaceAll(',','')).length,1,'eligible count should appear once')
    assert.equal(await page.locator('.funnel .stage').count(),6)
    const ringSizes = await page.locator('.fair svg').evaluateAll(nodes => nodes.map(node => node.getBoundingClientRect().width))
    assert.equal(ringSizes[0],ringSizes[1])
    const ringOverflow = await page.locator('.fair svg').evaluateAll(nodes => nodes.map(node => {
      const ring = node.getBoundingClientRect()
      const column = node.closest('article').getBoundingClientRect()
      return Math.max(0, column.left - ring.left, ring.right - column.right)
    }))
    assert.ok(ringOverflow.every(value => value <= 1), 'ring overflows its column')
    if (width === 1366) {
      for (const view of ['Flow','Grid']) {
        await page.getByRole('tab',{name:view}).click()
        for (const compare of [true,false]) {
          await page.locator('.toggle input').setChecked(compare)
          for (const days of [90,180]) {
            await page.getByRole('radio',{name:`${days} days`}).click()
            const gaps = await page.evaluate(() => {
              const panel = document.querySelector('.views > section:nth-child(2)')
              const pin = panel.querySelector('.pin').getBoundingClientRect()
              const caution = panel.querySelector('.caution').getBoundingClientRect()
              return {afterPin: Math.round(caution.top - pin.bottom), bottom: Math.round(panel.getBoundingClientRect().bottom - caution.bottom)}
            })
            console.log(JSON.stringify({width,view,compare,days,...gaps}))
            assert.ok(gaps.afterPin <= 40, 'caution is too far from the pin button')
            assert.ok(gaps.bottom <= 60, 'last content is too far from panel bottom')
          }
        }
      }
      await page.locator('.toggle input').check()
    }
    for (const view of ['Flow','Grid']) {
      await page.getByRole('tab',{name:view}).click()
      const metrics = await page.evaluate(() => {
        const sections = [...document.querySelectorAll('.views > section')]
        return {left:Math.round(sections[0].getBoundingClientRect().bottom),right:Math.round(sections[1].getBoundingClientRect().bottom),scroll:document.documentElement.scrollWidth,viewport:innerWidth}
      })
      console.log(JSON.stringify({width,view,...metrics}))
      assert.ok(metrics.scroll <= metrics.viewport, 'page overflow')
      if (width===1366) assert.ok(Math.abs(metrics.left-metrics.right)<=120,'column bottoms differ by more than 120px')
    }
    await page.locator('.open').click()
    assert.equal(await page.locator('.drawer h2').textContent(),'Decisions')
    assert.ok(await page.locator('.drawer').evaluate(el=>el.contains(document.activeElement)))
    assert.match(await page.locator('.drawer').innerText(),/60 days/)
    await page.getByRole('button',{name:'Reopen in explorer'}).click()
    assert.match(await page.locator('.fair').first().innerText(),/60 days/)
    assert.equal(await page.locator('[role=radio][aria-checked=true]').count(),0)
    assert.equal(await page.locator('[role=radio][tabindex="0"]').count(),1)
    assert.equal(await page.locator('[role=radio]').first().getAttribute('tabindex'),'0')
    assert.equal(await page.locator('.saved-window').innerText(),'Saved decision window: 60 days')
    await page.getByRole('radio',{name:'180 days'}).click()
    assert.equal(await page.locator('[role=radio][aria-checked=true]').textContent(),'180 days')
    assert.equal(await page.locator('.saved-window').isVisible(),false)
    assert.match(await page.locator('.history').first().innerText(),/Returned by the data cutoff/)
    await page.locator('.open').click()
    await page.keyboard.press('Escape')
    assert.equal(await page.locator('.drawer').isVisible(),false)
    assert.ok(await page.locator('.open').evaluate(el=>el===document.activeElement))
    await page.close()
  }
} finally { if (browser) await browser.close(); await server.close() }






