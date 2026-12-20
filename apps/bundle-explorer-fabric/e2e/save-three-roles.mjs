// What: Step 7 happy path on the deployed app. Saves one decision per role (pin as Category Manager, approve as Sales Lead, comment as Analyst) and captures the create request shape.
// Prerequisites: signed-in Edge profile ~/.pbi-automation-profile, env APP_URL, env RUN (marker text).
// Run: APP_URL=<url> RUN=<marker> node e2e/save-three-roles.mjs
// Expected: prints SAVED lines per role, writes screenshots to docs/proofs/fabric-decisions/ and e2e/captured-create.json (tokens removed).
import { createRequire } from 'node:module'
import { homedir } from 'node:os'
import { join } from 'node:path'
import { writeFileSync } from 'node:fs'
const require = createRequire(import.meta.url)
const { chromium } = require('../../bundle-explorer/node_modules/playwright-core')
const proofs = '../../docs/proofs/fabric-decisions/'
const RUN = process.env.RUN
const ctx = await chromium.launchPersistentContext(join(homedir(), '.pbi-automation-profile'), {channel:'msedge', headless:true, viewport:{width:1366,height:768}})
try {
  const page = ctx.pages()[0] ?? await ctx.newPage()
  const creates = []
  page.on('request', r => { if (r.method()==='POST' && /createDecision|create/i.test(r.postData()||'') && /Decision/.test(r.postData()||'')) creates.push({url:r.url().replace(/\/tenants\/[^/]+\/workspaces\/[^/]+\/appbackends\/[^/]+/,'/<scope>'), body:r.postData()}) })
  await page.goto(process.env.APP_URL)
  await page.waitForTimeout(5000)
  const b = page.getByRole('button',{name:'Sign in'}); if (await b.count()) { await b.first().click() }
  await page.locator('.pin').waitFor({timeout:60000})
  await page.waitForTimeout(1500)
  const pick = async role => { await page.selectOption('[name=role]', role); await page.waitForTimeout(300) }
  // Category Manager pins
  await pick('Category Manager')
  await page.click('.pin')
  await page.fill('[name=action]', 'TEST '+RUN+' Offer a helmet to Touring buyers')
  await page.fill('[name=expected]', 'More Touring buyers return within 90 days')
  await page.screenshot({path:proofs+'run-1-pin-form.png'})
  await page.click('.editor .solid')
  await page.waitForSelector('.editor', {state:'hidden', timeout:30000})
  console.log('SAVED pin as Category Manager')
  // Sales Lead approves
  await pick('Sales Lead')
  await page.click('.open')
  await page.locator('.proposal', {hasText:RUN}).getByRole('button',{name:'Approve'}).click()
  await page.fill('[name=action]', 'TEST '+RUN+' Evidence is clear, go ahead')
  await page.click('.editor .solid')
  await page.waitForSelector('.editor', {state:'hidden', timeout:30000})
  console.log('SAVED approve as Sales Lead')
  // Analyst comments
  await pick('Analyst')
  await page.locator('.proposal', {hasText:RUN}).getByRole('button',{name:'Comment'}).click()
  await page.fill('[name=action]', 'TEST '+RUN+' Please recheck the 180 day window')
  await page.click('.editor .solid')
  await page.waitForSelector('.editor', {state:'hidden', timeout:30000})
  console.log('SAVED comment as Analyst')
  await page.screenshot({path:proofs+'run-2-drawer-columns.png'})
  await page.click('.log')
  await page.screenshot({path:proofs+'run-3-history.png'})
  // reload and confirm rows come back from the database
  await page.reload(); await page.locator('.pin').waitFor({timeout:60000}); await page.waitForTimeout(2000)
  console.log('AFTER RELOAD', await page.innerText('.open'))
  await page.click('.open'); await page.waitForTimeout(500)
  await page.screenshot({path:proofs+'run-4-after-reload.png'})
  writeFileSync('e2e/captured-create.json', JSON.stringify(creates.slice(0,3), null, 1))
  console.log('captured creates', creates.length)
} finally { await ctx.close() }
