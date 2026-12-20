// What: open the deployed Bundle and Return Explorer in the signed-in automation Edge profile, time how long the live
//       model load takes, check the 2013 All numbers on screen, switch Country to Australia, and save screenshots.
// Prerequisites: Edge, profile folder ~/.pbi-automation-profile signed in, playwright-core path in PW_PATH, env APP_URL, env OUT.
// Run: PW_PATH=<.../playwright-core> APP_URL=<hosting url> OUT=<folder> node scripts/09_app/10_live_app_proof_readonly.mjs
// Expected: prints seconds to data, PASS lines for 12,521 / 41.1% / 826 and 7,500, writes live-2013-all.png and live-australia.png; exit 1 on any FAIL.
import { createRequire } from 'node:module'
import { homedir } from 'node:os'
import { join } from 'node:path'
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_PATH)
const ctx = await chromium.launchPersistentContext(join(homedir(), '.pbi-automation-profile'), { channel: 'msedge', headless: true, viewport: { width: 1366, height: 768 } })
let fail = false
const check = (name, ok) => { console.log(`${ok ? 'PASS' : 'FAIL'}: ${name}`); if (!ok) fail = true }
try {
  const page = ctx.pages()[0] ?? await ctx.newPage()
  const t0 = Date.now()
  await page.goto(process.env.APP_URL)
  await page.waitForTimeout(4000)
  const b = page.getByRole('button', { name: 'Sign in' })
  if (await b.count()) { await b.first().click(); await page.waitForTimeout(8000) }
  const sawLoading = await page.getByText('Loading from the semantic model').count() > 0
  await page.waitForSelector('[name=year]', { timeout: 180000 })
  const secs = ((Date.now() - t0) / 1000).toFixed(1)
  console.log('seconds from open to data on screen:', secs, '| loading text seen:', sawLoading)
  await page.waitForTimeout(2500)
  const text = await page.innerText('body')
  if (process.env.DUMP) console.log(text.slice(0, 4000))
  check('loading text shown first', sawLoading)
  await page.screenshot({ path: join(process.env.OUT, 'live-2013-all.png') })
  check('2013 All new buyers 12,521 on screen', text.includes('12,521'))
  check('Touring + Helmets 41.1% on screen', text.includes('41.1%'))
  await page.getByRole('radio', { name: '90 days' }).click()
  await page.check('[type=checkbox]')
  await page.waitForTimeout(1500)
  const cmp = await page.innerText('body')
  check('add-on only 826 of 7,500 on screen (90 days, Compare on)', cmp.includes('826') && cmp.includes('7,500'))
  await page.screenshot({ path: join(process.env.OUT, 'live-compare-90.png') })
  await page.selectOption('[name=country]', 'Australia')
  await page.waitForTimeout(2500)
  const aus = await page.innerText('body')
  const sales = (x) => (x.match(/Sales\s+([\d,]+)/) ?? [])[1]
  check(`Australia sales differ from All (${sales(cmp)} vs ${sales(aus)})`, Boolean(sales(cmp)) && Boolean(sales(aus)) && sales(aus) !== sales(cmp))
  await page.screenshot({ path: join(process.env.OUT, 'live-australia.png') })
} finally { await ctx.close() }
process.exitCode = fail ? 1 : 0
