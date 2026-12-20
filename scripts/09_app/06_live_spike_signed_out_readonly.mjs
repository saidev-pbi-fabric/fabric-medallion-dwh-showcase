// What: open the deployed spike app in a brand-new Edge profile with no sign-in, to record what an unauthenticated visitor sees.
// Prerequisites: Edge, playwright-core path in PW_PATH, env APP_URL, env TMP_PROFILE (an empty folder), env OUT.
// Run: PW_PATH=<.../playwright-core> APP_URL=<url> TMP_PROFILE=<empty folder> OUT=<folder> node scripts/09_app/06_live_spike_signed_out_readonly.mjs
// Expected: prints the final host and visible text; writes signed-out.png to OUT. No query results appear.
import { createRequire } from 'node:module'
import { join } from 'node:path'
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_PATH)
const ctx = await chromium.launchPersistentContext(process.env.TMP_PROFILE, { channel: 'msedge', headless: true, viewport: { width: 1366, height: 768 } })
try {
  const page = await ctx.newPage()
  await page.goto(process.env.APP_URL)
  await page.waitForTimeout(8000)
  console.log('final host:', new URL(page.url()).host)
  console.log((await page.innerText('body')).slice(0, 500))
  await page.screenshot({ path: join(process.env.OUT, 'signed-out.png') })
} finally { await ctx.close() }
