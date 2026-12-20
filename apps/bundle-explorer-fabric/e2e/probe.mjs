// What: open the deployed app in the signed-in automation Edge profile and save a screenshot plus visible text.
// Prerequisites: Edge installed, profile folder ~/.pbi-automation-profile signed in, playwright-core from apps/bundle-explorer/node_modules, env APP_URL.
// Run: APP_URL=<hosting url> node e2e/probe.mjs
// Expected: prints the page title and first text lines; writes docs/proofs/fabric-decisions/probe.png
import { createRequire } from 'node:module'
import { homedir } from 'node:os'
import { join } from 'node:path'
const require = createRequire(import.meta.url)
const { chromium } = require('../../bundle-explorer/node_modules/playwright-core')
const ctx = await chromium.launchPersistentContext(join(homedir(), '.pbi-automation-profile'), {channel:'msedge', headless:true, viewport:{width:1366,height:768}})
try {
  const page = ctx.pages()[0] ?? await ctx.newPage()
  await page.goto(process.env.APP_URL)
  await page.waitForTimeout(6000)
  const b = page.getByRole('button',{name:'Sign in'}); if (await b.count()) { await b.first().click(); await page.waitForTimeout(15000) }
  console.log('URL', page.url().split('?')[0])
  console.log((await page.innerText('body')).slice(0, 600))
  await page.screenshot({path:'../../docs/proofs/fabric-decisions/probe.png'})
} finally { await ctx.close() }
