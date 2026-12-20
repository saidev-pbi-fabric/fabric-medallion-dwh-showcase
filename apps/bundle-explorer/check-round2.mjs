// Verify linked views after npm install and npm run build. Requires Edge.
// npm run check:round2 prints four PASS lines and saves seven round4 screenshots.
import { createServer } from 'vite'
import { chromium } from 'playwright-core'
import { strict as assert } from 'node:assert'
import { pathToFileURL } from 'node:url'

const out = '../../docs/proofs/bundle-explorer/'
const server = await createServer({server:{host:'127.0.0.1',port:0},logLevel:'error'})
let browser
try {
  await server.listen()
  const {summarize, percent} = await server.ssrLoadModule('/src/data.ts')
  const number = n => n.toLocaleString('en-US')
  browser = await chromium.launch({channel:'msedge',headless:true})
  for (const [label, url] of [['app', server.resolvedUrls.local[0]], ['mockup', pathToFileURL('mockup.html').href]]) {
    for (const reducedMotion of ['reduce','no-preference']) {
      const page = await browser.newPage({viewport:{width:1366,height:768}, reducedMotion, permissions:['clipboard-read','clipboard-write']})
      const errors = []
      page.setDefaultTimeout(5000)
      page.on('pageerror',e => errors.push(e.message))
      page.on('console',m => { if (m.type() === 'error') errors.push(m.text()) })
      await page.goto(url)
      await page.evaluate(() => document.fonts.ready)
      await page.waitForTimeout(1200)
      const shoot = async name => {
        if (label === 'app' && reducedMotion === 'reduce') {
          await page.mouse.move(0,0)
          await page.screenshot({path:`${out}round4-${name}.png`,fullPage:name.endsWith("default")})
        }
      }
      const fits = async () => assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'horizontal scroll')
      const size = await page.locator('h1').evaluate(el => parseFloat(getComputedStyle(el).fontSize))
      assert(size <= 20, 'h1 size ' + size)
      await fits()
      const paths = page.locator('.links path')
      assert((await paths.count()) > 0, 'no ribbons')
      const settle = async () => {
        if (reducedMotion !== 'reduce') await page.waitForTimeout(500)
        await fits()
      }
      const visible = async selector => assert(await page.locator(selector).isVisible(),selector)
      const radio = days => page.getByRole('radio',{name:days+' days',exact:true})
      const checkWindow = async (days,bike='Mountain Bikes',addon='Helmets') => {
        await settle()
        const data = summarize(await page.locator('[name=year]').inputValue(),
          await page.locator('[name=country]').inputValue(),days)
        const {group} = data.cell(bike,addon)
        assert.equal(await radio(days).getAttribute('aria-checked'),'true')
        assert.equal(await page.getByRole('radio',{checked:true}).count(),1)
        const checkRing = async (i,g) => {
          const panel = page.locator('.flow article').nth(i)
          assert.equal(await panel.locator('.fair span').innerText(),'Back in '+days+' days')
          assert.equal(await panel.locator('strong').innerText(),percent(g.rate))
          const rate = Number(await panel.locator('.rate').getAttribute('data-rate'))
          assert(Math.abs(rate - (g.rate ?? 0)) < 1e-9,'ring sweep')
          const line = await panel.locator('.eligible').innerText()
          if (g.eligible) {
            assert(line.startsWith(number(g.back)+' of '+number(g.eligible)+' eligible buyers'),line)
            if (!g.back) assert(line.includes('None returned in this window'))
          } else assert(line.startsWith('No '),line)
        }
        await checkRing(0,group)
        if (await page.getByRole('checkbox').isChecked()) await checkRing(1,data.comparison)
        assert.deepEqual(await page.locator('.funnel b').allTextContents(),
          [group.buyers,group.eligible,group.back].map(number))
        assert.equal(await page.locator('.funnel small').textContent(),
          number(group.buyers-group.eligible)+` ${group.buyers-group.eligible===1?'buyer':'buyers'} had less than ${days} days of follow-up and ${group.buyers-group.eligible===1?'is':'are'} excluded from this rate.`)
        assert((await page.locator('.funnel').textContent()).includes(days+' days'))
      }
      await visible('.note')
      await visible('.ribbons')
      await visible('.returns')
      assert.equal(await page.locator('.types span').count(),3)
      await checkWindow(90,'Touring Bikes')
      const checkContrast = async ()=> {
        const lowest = await page.evaluate(()=>{
          const swatch=document.createElement('canvas').getContext('2d')
          function luminance(color) {
            swatch.fillStyle=color
            swatch.fillRect(0,0,1,1)
            const [r,g,b]=[...swatch.getImageData(0,0,1,1).data].map(n=>n/255)
              .map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4)
            return .2126*r+.7152*g+.0722*b
          }
          const scores=[]
          for (const el of document.querySelectorAll('body *')) {
            if (!el.getClientRects().length || ![...el.childNodes].some(n=>n.nodeType===3 && n.textContent.trim())) continue
            let parent=el
            while (parent!==document.body && getComputedStyle(parent).backgroundColor==='rgba(0, 0, 0, 0)') parent=parent.parentElement
            const style=getComputedStyle(el)
            const fg=luminance(el instanceof SVGElement?style.fill:style.color)
            const bg=luminance(el.matches('.pair-label text')?getComputedStyle(el.previousElementSibling).fill:getComputedStyle(parent).backgroundColor)
            scores.push({ratio:(Math.max(fg,bg)+.05)/(Math.min(fg,bg)+.05),tag:el.tagName})
          }
          return scores.sort((a,b)=>a.ratio-b.ratio)[0]
        })
        assert(lowest.ratio>=4.5,JSON.stringify(lowest))
      }
      await checkContrast()
      const checkBounds = async ()=>assert(await page.locator('.nodes').evaluate(g=>{
        const bounds=g.getBBox()
        return bounds.y+bounds.height <= 406
      }),'chart labels clipped')
      await checkBounds()
      await shoot('light-default')
      const click = name => page.getByRole('button',{name,exact:true}).click()
      const open = ()=>page.locator('.open').click()
      const role = value=>page.selectOption('[name=role]',value)
      await click('Night')
      assert.equal(await page.locator('html').getAttribute('data-theme'),'night')
      await fits()
      await checkContrast()
      await shoot('night-default')
      await click('Light')
      await open()
      await visible('.content p')
      await click('Close')
      await page.mouse.move(0,0)
      await page.waitForTimeout(450)
      const cdp = await page.context().newCDPSession(page)
      await cdp.send('Performance.enable')
      const metrics = async ()=>Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map(m=>[m.name,m.value]))
      const browserSession = await browser.newBrowserCDPSession()
      const processSeconds = async ()=> (await browserSession.send('SystemInfo.getProcessInfo')).processInfo
        .reduce((total,process)=>total+process.cpuTime,0)
      const startCPU = await processSeconds()
      const a = await metrics()
      await page.waitForTimeout(4000)
      const b = await metrics()
      const processCPU = 100*((await processSeconds())-startCPU)/(b.Timestamp-a.Timestamp)
      await browserSession.detach()
      console.log('Edge processes, one core equivalent',processCPU.toFixed(2)+'%')
      const cpu = 100*(b.TaskDuration-a.TaskDuration)/(b.Timestamp-a.Timestamp)
      console.log(label,reducedMotion,'idle renderer main thread',cpu.toFixed(2)+'%')
      assert(cpu<5 && processCPU<5,'idle CPU')
      const dots = ()=>page.locator('canvas').evaluate(el=>el.toDataURL())
      const frame = await dots()
      await page.waitForTimeout(200)
      assert.equal(frame===await dots(),reducedMotion==='reduce')
      // Find a true hit within the ribbon, even where the bounding box crosses other paths.
      const ribbon = page.getByRole('button',{name:/^Mountain Bikes \+ Helmets,/})
      const point = await ribbon.evaluate(el => {
        const box = el.getBoundingClientRect()
        for (let x=box.right-4;x>box.left;x-=8) {
          for (let y=box.top;y<box.bottom;y++) {
            if (document.elementFromPoint(x,y) === el) return {x,y}
          }
        }
      })
      assert(point,'no clickable ribbon')
      await page.mouse.click(point.x,point.y)
      assert.equal(await ribbon.getAttribute('aria-pressed'),'true')
      await checkWindow(90)
      await radio(30).click()
      await checkWindow(30)
      for (const days of [60,90]) {
        await page.keyboard.press('ArrowRight')
        assert(await radio(days).evaluate(el => document.activeElement === el))
        await checkWindow(days)
      }
      const sweep = page.locator('.flow .rate')
      const start = await sweep.getAttribute('d')
      await radio(180).click()
      await page.waitForTimeout(80)
      const mid = await sweep.getAttribute('d')
      await checkWindow(180)
      const end = await sweep.getAttribute('d')
      assert.notEqual(start,end)
      if (reducedMotion === 'reduce') assert.equal(mid,end)
      else assert.notEqual(mid,end)
      await page.getByRole('button',{name:'Hide'}).click()
      assert(await page.locator('.note').isHidden())
      await page.getByRole('button',{name:'Show'}).click()
      await visible('.note')
      await page.getByRole('tab',{name:'Grid'}).click()
      await visible('.legend')
      await checkContrast()
      await click('Night')
      await checkContrast()
      await click('Light')
      const cell = page.getByRole('button',{name:/^Road Bikes \+ Helmets,/})
      await cell.click()
      assert.equal(await cell.getAttribute('aria-pressed'),'true')
      await checkWindow(180,'Road Bikes')
      await page.getByRole('tab',{name:'Flow'}).click()
      const d0 = await paths.first().getAttribute('d')
      await page.selectOption('select[name=year]','2012')
      await page.waitForTimeout(120)
      const dMid = await paths.first().getAttribute('d')
      await page.waitForTimeout(1000)
      const dEnd = await paths.first().getAttribute('d')
      assert.notEqual(d0, dEnd, 'ribbon did not change with year')
      if (reducedMotion === 'reduce') assert.equal(dMid, dEnd, 'reduced motion should be instant')
      else assert.notEqual(dMid, dEnd, 'no transition in flight')
      assert.equal(await page.locator('dd').last().innerText(),number(summarize('2012','All').totals.new_buyers))
      await checkWindow(180,'Road Bikes')
      await page.selectOption('select[name=year]','2013')
      await page.selectOption('select[name=country]',{index:2})
      await page.getByRole('checkbox').check()
      await checkWindow(180,'Road Bikes')
      await radio(30).click()
      await checkWindow(30,'Road Bikes')
      assert((await page.locator('aside h4').innerText()).includes('Road + Helmets'))
      await page.getByRole('checkbox').uncheck()
      await checkWindow(30,'Road Bikes')
      assert.equal(await page.locator('.flow article').count(),1)
      await page.selectOption('[name=country]','All')
      await radio(90).click()
      await settle()
      await page.getByRole('tab',{name:'Grid'}).click()
      await ribbon.click()
      await page.getByRole('tab',{name:'Flow'}).click()
      await checkWindow(90)
      assert.equal(await page.locator('.pair-label text').textContent(),'924 orders')
      const propose = async (action,result,first=false)=>{
        await click('Pin as proposal')
        await page.fill('[name=action]',action)
        await page.fill('[name=expected]',result)
        if (first) await shoot('pin-form')
        await click('Save proposal')
        if (reducedMotion==='reduce') assert.equal(await page.locator('.flight').count(),0)
        else {
          if (first && label==='app') {
            await page.locator('.flight').evaluate(el=>{
              const animation=el.getAnimations()[0]
              animation.pause()
              animation.currentTime=320
            })
            await page.screenshot({path:out+'round4-mid-flight.png',fullPage:true})
            await page.locator('.flight').evaluate(el=>el.getAnimations()[0].play())
          }
          await page.locator('.flight').waitFor({state:'detached'})
        }
      }
      await propose('Test a helmet offer on Mountain bikes','Raise the share of orders with helmets to 30%.',true)
      await page.reload()
      await page.waitForSelector('.pin')
      await settle()
      assert.equal(await page.locator('.open b').textContent(),'(1)')
      await propose('Discount Touring helmets','Bring more first-time buyers back within 90 days.')
      await page.selectOption('[name=year]','2012')
      await page.selectOption('[name=country]','Australia')
      await radio(60).click()
      await settle()
      await checkBounds()
      await propose('Review the Touring range in Australia','Identify gaps in the helmet range.')
      await role('Sales Lead')
      await open()
      const cards = page.locator('.proposal')
      const mountain = cards.filter({hasText:'Mountain bikes'})
      const review = async (card,verb,reason)=>{
        await card.getByRole('button',{name:verb}).click()
        await page.fill('[name=action]',reason)
        await page.locator('.editor .solid').click()
        await settle()
      }
      await review(mountain,'Approve','Run a small trial and measure helmet share.')
      await review(cards.filter({hasText:'Discount Touring'}),'Reject','Check the margin before offering a discount.')
      assert.deepEqual(await page.locator('.columns h3').allTextContents(),['Proposed (1)','Approved (1)','Rejected (1)'])
      await shoot('drawer-columns')
      await click('Close')
      await role('Analyst')
      assert(await page.locator('.pin').isDisabled())
      assert.match(await page.locator('#restriction').innerText(),/Category Manager/)
      await open()
      for (const name of ['Approve','Reject']) assert(await page.getByRole('button',{name,exact:true}).isDisabled())
      assert.match(await cards.first().innerText(),/Only the Sales Lead/)
      await checkContrast()
      await shoot('analyst-disabled')
      await review(mountain,'Comment','Compare the next 90 days with this sample.')
      await click('History')
      assert.equal(await page.locator('.content li').count(),6)
      await shoot('history')
      await click('Decisions')
      await mountain.getByText('Copy summary').click()
      await page.getByText('Summary copied.').waitFor()
      const copied = await page.evaluate(()=>navigator.clipboard.readText())
      for (const part of ['924','26.6%','189','102','2.9%','Approved']) assert(copied.includes(part),part)
      const [download] = await Promise.all([page.waitForEvent('download'),click('Download CSV')])
      let csv=''
      for await (const chunk of await download.createReadStream()) csv+=chunk
      assert.equal(csv.trim().split(/\r?\n/).length,4)
      assert(csv.includes('924') && csv.includes('2.9%'))
      await mountain.getByText('Reopen in explorer').click()
      assert.equal(await page.inputValue('[name=country]'),'All')
      assert.equal(await page.inputValue('[name=year]'),'2013')
      await checkWindow(90)
      assert.equal(await ribbon.getAttribute('aria-pressed'),'true')
      await open()
      await cards.first().getByText('Reopen in explorer').click()
      assert.equal(await page.inputValue('[name=country]'),'Australia')
      assert.equal(await page.inputValue('[name=year]'),'2012')
      await checkWindow(60,'Touring Bikes')
      await open()
      page.once('dialog',d=>d.accept())
      await click('Reset demo data')
      assert.equal(await cards.count(),0)
      await fits()
      assert.deepEqual(errors, [])
      console.log(`PASS ${label} reduced-motion=${reducedMotion} h1=${size}px`)
      await page.close()
    }
  }
} finally {
  await browser?.close()
  await server.close()
}
