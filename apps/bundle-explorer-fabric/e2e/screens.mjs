// What: take redacted screenshots of the deployed app (no saving, read-only). The signed-in email domain is replaced on screen before each shot.
// Prerequisites: signed-in Edge profile ~/.pbi-automation-profile, env APP_URL.
// Run: APP_URL=<url> node e2e/screens.mjs
// Expected: writes 01-explorer.png ... 06-pin-form.png to docs/proofs/fabric-decisions/review/.
import { createRequire } from 'node:module'
import { homedir } from 'node:os'
import { join } from 'node:path'
const require = createRequire(import.meta.url)
const { chromium } = require('../../bundle-explorer/node_modules/playwright-core')
const out = '../../docs/proofs/fabric-decisions/review/'
const ctx = await chromium.launchPersistentContext(join(homedir(), '.pbi-automation-profile'), {channel:'msedge', headless:true, viewport:{width:1366,height:768}})
try {
  const page = ctx.pages()[0] ?? await ctx.newPage()
  await page.goto(process.env.APP_URL); await page.waitForTimeout(5000)
  const b = page.getByRole('button',{name:'Sign in'}); if (await b.count()) await b.first().click()
  await page.locator('.pin').waitFor({timeout:60000}); await page.waitForTimeout(2500)
  const redact = () => page.evaluate(() => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); for (let n; (n = w.nextNode());) n.nodeValue = n.nodeValue.replace(/[\w.]+@[\w.-]+/g, 'signed-in user') })
  const shot = async name => { await redact(); await page.screenshot({path: out+name}) }
  await shot('01-explorer.png')
  await page.click('.open'); await page.waitForTimeout(600); await shot('02-decisions-columns.png')
  await page.evaluate(() => document.querySelector('.drawer').scrollTo?.(0,0))
  await page.click('.log'); await page.waitForTimeout(400); await shot('03-history.png')
  await page.click('.close')
  await page.selectOption('[name=role]','Analyst'); await page.click('.open'); await page.waitForTimeout(500); await page.click('.board'); await shot('04-analyst-view.png'); await page.click('.close')
  await page.selectOption('[name=role]','Category Manager'); await page.click('.pin'); await page.waitForTimeout(400); await shot('05-pin-form.png')
  await page.click('.editor button[type=button]')
  await page.click('text=Night'); await page.waitForTimeout(800); await shot('06-night.png')
} finally { await ctx.close() }
