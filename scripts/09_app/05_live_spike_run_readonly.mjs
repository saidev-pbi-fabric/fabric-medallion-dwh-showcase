// What: open the deployed live-query spike app in the signed-in automation Edge profile, wait for the three
//       aggregate checks, click "Run again", and save text and screenshots. Counts only, no customer rows.
// Prerequisites: Edge, profile folder ~/.pbi-automation-profile signed in, playwright-core path in PW_PATH, env APP_URL.
// Run: PW_PATH=<.../node_modules/playwright-core> APP_URL=<hosting url> OUT=<folder> node scripts/09_app/05_live_spike_run_readonly.mjs
// Expected: prints cold-load seconds, the first and second run tables, and writes run1.png and run2.png to OUT.
import { createRequire } from 'node:module'
import { homedir } from 'node:os'
import { join } from 'node:path'
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_PATH)
const out = process.env.OUT
const ctx = await chromium.launchPersistentContext(join(homedir(), '.pbi-automation-profile'), { channel: 'msedge', headless: true, viewport: { width: 1366, height: 768 } })
try {
  const page = ctx.pages()[0] ?? await ctx.newPage()
  const t0 = Date.now()
  await page.goto(process.env.APP_URL)
  await page.waitForTimeout(4000)
  const b = page.getByRole('button', { name: 'Sign in' })
  if (await b.count()) { await b.first().click(); await page.waitForTimeout(12000) }
  const done = (re) => page.waitForFunction((s) => new RegExp(s).test(document.body.innerText), re, { timeout: 120000 })
  await done('Total: \\d')
  console.log('cold load to result (s):', ((Date.now() - t0) / 1000).toFixed(1))
  const run1 = await page.innerText('body')
  console.log('--- run 1 ---\n' + run1)
  if ((run1.match(/PASS/g) ?? []).length !== 3 || /FAIL/.test(run1)) { console.log('RESULT: FAIL, run 1 is not 3 PASS'); process.exitCode = 1 }
  await page.screenshot({ path: join(out, 'run1.png') })
  const again = page.getByRole('button', { name: 'Run again' })
  if (!(await again.count())) { console.log('RESULT: FAIL, no Run again button'); process.exitCode = 1 } else {
    await again.click(); await page.waitForTimeout(500)
    await done('Re-run 1 complete[\\s\\S]*Total: \\d')
    const run2 = await page.innerText('body')
    console.log('--- run 2 ---\n' + run2)
    if ((run2.match(/PASS/g) ?? []).length !== 3 || /FAIL/.test(run2)) { console.log('RESULT: FAIL, run 2 is not 3 PASS'); process.exitCode = 1 }
    await page.screenshot({ path: join(out, 'run2.png') })
  }
} finally { await ctx.close() }
