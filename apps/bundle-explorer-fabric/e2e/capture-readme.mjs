// What: take the README screenshots of the deployed explorer by script. Read-only: it saves no decisions.
//   Shots: flow all countries, flow for the top country, grid for the second country, returns panel at 90 and 180 days, decisions drawer.
//   Safety: before each shot, emails and employer words on the page are replaced, then the page text is checked.
//   If an "@", an employer word or the work name still shows, the script stops and writes nothing more.
// Prerequisites: signed-in Edge profile ~/.pbi-automation-profile; env APP_URL (deployed app link); env BLOCK_WORDS (comma list of words that must never show).
// Run (from apps/bundle-explorer-fabric): APP_URL=<url> BLOCK_WORDS=<w1,w2> node e2e/capture-readme.mjs
// Expected: PNG files in docs/proofs/fabric-decisions/readme-shots/ and facts.json with the two chosen countries and their order counts.
import { createRequire } from 'node:module'
import { homedir } from 'node:os'
import { join } from 'node:path'
import { writeFileSync, mkdirSync } from 'node:fs'
const require = createRequire(import.meta.url)
const { chromium } = require('../../bundle-explorer/node_modules/playwright-core')
const out = '../../docs/proofs/fabric-decisions/readme-shots/'
mkdirSync(out, { recursive: true })
const block = (process.env.BLOCK_WORDS ?? '').split(',').map(s => s.trim().toLowerCase()).filter(Boolean)
if (!block.length) throw new Error('Set BLOCK_WORDS so the leak check has words to look for')
const ctx = await chromium.launchPersistentContext(join(homedir(), '.pbi-automation-profile'), { channel: 'msedge', headless: true, viewport: { width: 1366, height: 900 } })
try {
  const page = ctx.pages()[0] ?? await ctx.newPage()
  await page.goto(process.env.APP_URL); await page.waitForTimeout(5000)
  const signIn = page.getByRole('button', { name: 'Sign in' }); if (await signIn.count()) await signIn.first().click()
  await page.locator('.pin').waitFor({ timeout: 90000 }); await page.waitForTimeout(2500)
  // Replace emails and employer words in every text node and form value, then check the text.
  const clean = async () => {
    await page.evaluate(words => {
      // The demo persona shown in the drawer header is "Mira Cole", so every real sign-in name becomes mira.cole.
      const fix = s => { let t = s.replace(/[\w.+-]+@[\w.-]+\.\w+/g, 'mira.cole'); for (const w of words) t = t.replace(new RegExp(w, 'gi'), 'mira.cole'); return t }
      const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT)
      for (let n; (n = walker.nextNode());) n.nodeValue = fix(n.nodeValue)
      for (const el of document.querySelectorAll('[title],[aria-label]')) {
        for (const a of ['title', 'aria-label']) if (el.hasAttribute(a)) el.setAttribute(a, fix(el.getAttribute(a)))
      }
    }, block)
    const text = (await page.evaluate(() => document.body.innerText)).toLowerCase()
    if (text.includes('@')) throw new Error('STOP: an "@" is still on the page')
    for (const w of block) if (text.includes(w)) throw new Error('STOP: a blocked word is still on the page')
  }
  const shot = async (name, target) => { await clean(); await (target ?? page).screenshot(target ? { path: out + name } : { path: out + name, fullPage: true }); console.log('saved', name) }
  const orders = async () => Number((await page.locator('dl [role=none], dl div').filter({ hasText: 'Orders' }).first().innerText()).replace(/\D/g, ''))
  // Pick the two countries with the most orders in 2013.
  const names = await page.locator('[name=country] option').allTextContents()
  const counts = []
  for (const c of names.filter(n => n !== 'All')) { await page.selectOption('[name=country]', c); await page.waitForTimeout(400); counts.push({ country: c, orders: await orders() }) }
  counts.sort((a, b) => b.orders - a.orders)
  const first = counts[0]; let second
  const setWindow = async d => { const r = page.getByRole('radio', { name: new RegExp(`^${d}`) }); if (await r.count()) await r.first().click(); else await page.click(`text=${d} days`); await page.waitForTimeout(500) }
  // Select the Mountain + Helmets pair (grid cell), keep compare on, so every shot shows real return numbers.
  const pickMountainHelmets = async () => {
    await page.click('#grid-tab'); await page.waitForTimeout(400)
    await page.locator('#grid tbody tr', { hasText: 'Helmets' }).first().locator('td').nth(1).click()
    await page.click('#flow-tab'); await page.waitForTimeout(500)
    const compare = page.locator('.toggle input'); if (!(await compare.isChecked())) await compare.check()
  }
  // 1. flow, all countries, 180 days
  await page.selectOption('[name=country]', 'All'); await setWindow(180); await pickMountainHelmets(); await page.waitForTimeout(600); await shot('01-flow-all-countries.png')
  // 2. flow, top country
  await page.selectOption('[name=country]', first.country); await page.waitForTimeout(700); await shot('02-flow-' + first.country.toLowerCase().replace(/\W+/g, '-') + '.png')
  // 3. grid, next country whose Mountain + Helmets group is not empty (an "N/A" ring tells a reader nothing)
  for (const c of counts.slice(1)) {
    await page.selectOption('[name=country]', c.country); await page.waitForTimeout(600)
    if (!(await page.locator('.flow').innerText()).includes('N/A')) { second = c; break }
  }
  if (!second) throw new Error('STOP: every other country shows an N/A ring, so there is no good grid shot')
  writeFileSync(out + 'facts.json', JSON.stringify({ year: 2013, chosen: [first, second], all: counts }, null, 2))
  await page.selectOption('[name=country]', second.country); await page.click('#grid-tab'); await page.waitForTimeout(700); await shot('03-grid-' + second.country.toLowerCase().replace(/\W+/g, '-') + '.png')
  // 4 and 5. returns panel at 90 and 180 days, all countries, compare on
  await page.click('#flow-tab'); await page.selectOption('[name=country]', 'All')
  const compare = page.locator('.toggle input'); if (!(await compare.isChecked())) await compare.check()
  // Crop to the right panel from its top to just under the Pin button, so the picture has no empty tail.
  const panel = page.locator('main section').nth(1)
  const cropPanel = async name => {
    await clean()
    const p = await panel.boundingBox(); const b = await page.locator('.pin').boundingBox()
    await page.screenshot({ path: out + name, fullPage: true, clip: { x: p.x, y: p.y, width: p.width, height: b.y + b.height + 14 - p.y } }); console.log('saved', name)
  }
  await setWindow(90); await cropPanel('04-returns-90-days.png')
  await setWindow(180); await cropPanel('05-returns-180-days.png')
  // 6. decisions drawer
  // Viewport shot only: the drawer is a fixed panel, so a full-page shot would cut it off.
  await page.click('.open'); await page.waitForTimeout(700); await clean()
  await page.screenshot({ path: out + '06-decisions-drawer.png' }); console.log('saved 06-decisions-drawer.png')
} finally { await ctx.close() }
