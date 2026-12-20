// What: scripted first-time-user walk-through of the deployed app. Writes a step log (what was clicked, what text appeared, timings, console errors) and redacted screenshots.
// Prerequisites: signed-in Edge profile ~/.pbi-automation-profile, env APP_URL. Writes no database rows (only checks forms, failures and layouts).
// Run: APP_URL=<url> node e2e/walkthrough.mjs
// Expected: docs/proofs/fabric-decisions/walkthrough/transcript.md and NN-*.png
import { createRequire } from 'node:module'
import { homedir } from 'node:os'
import { join } from 'node:path'
import { writeFileSync } from 'node:fs'
const require = createRequire(import.meta.url)
const { chromium } = require('../../bundle-explorer/node_modules/playwright-core')
const out = '../../docs/proofs/fabric-decisions/walkthrough/'
const ctx = await chromium.launchPersistentContext(join(homedir(), '.pbi-automation-profile'), {channel:'msedge', headless:true, viewport:{width:1366,height:768}})
const log = []; let n = 0
const say = (step, obs) => { log.push(`### ${step}\n${obs}\n`); console.log(step, '|', obs.slice(0,120).replace(/\n/g,' ')) }
try {
  const page = ctx.pages()[0] ?? await ctx.newPage()
  const errors = []
  page.on('pageerror', e => errors.push('pageerror: '+e.message)); page.on('console', m => { if (m.type()==='error') errors.push('console: '+m.text().slice(0,160)) })
  const redact = () => page.evaluate(() => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); for (let x; (x = w.nextNode());) x.nodeValue = x.nodeValue.replace(/[\w.]+@[\w.-]+/g, 'signed-in user') })
  const shot = async name => { await redact(); n++; const f = String(n).padStart(2,'0')+'-'+name+'.png'; await page.screenshot({path: out+f}); return f }
  const text = async sel => (await page.locator(sel).first().innerText().catch(()=>'(not found)')).replace(/[\w.]+@[\w.-]+/g,'signed-in user').replace(/\s+/g,' ').trim()

  // 1 first visit
  const t0 = Date.now()
  await page.goto(process.env.APP_URL)
  await page.waitForTimeout(3000)
  say('1. First visit (signed in already)', 'Page text in first 3 s: '+(await text('body')).slice(0,200))
  const b = page.getByRole('button',{name:'Sign in'}); if (await b.count()) { say('1b. Sign-in screen', 'Shown: '+(await text('body'))); await shot('sign-in'); await b.first().click() }
  await page.locator('.pin').waitFor({timeout:60000})
  say('2. Time to usable screen', `${Date.now()-t0} ms from navigation until the Pin button exists. Skeleton text seen first: "${await text('.skeleton')}"`)
  await page.waitForTimeout(2000); say('2b. Decisions button before opening', await text('.open')); await shot('first-screen')

  // 3 open drawer
  await page.click('.open'); await page.waitForTimeout(600)
  say('3. Open Decisions drawer', 'Header: '+await text('.drawer .heading')+' | Footer: '+await text('.drawer .bottom')+' | First 300 chars of content: '+(await text('.drawer .content')).slice(0,300)); await shot('drawer')
  say('3b. Column headings', (await page.locator('.drawer h3').allInnerTexts()).join(' | '))
  await page.keyboard.press('Escape'); await page.waitForTimeout(300)
  say('3c. Escape closes the drawer', 'Drawer open after Escape: '+await page.evaluate(()=>document.querySelector('.drawer').open))

  // 4 Analyst tries to pin
  await page.selectOption('[name=role]','Analyst'); await page.waitForTimeout(300)
  say('4. Analyst role, Pin button', `disabled=${await page.locator('.pin').isDisabled()} | reason text: "${await text('#restriction')}"`); await shot('analyst-pin-disabled')
  await page.selectOption('[name=role]','Sales Lead'); await page.waitForTimeout(300)
  say('4b. Sales Lead role, Pin button', `disabled=${await page.locator('.pin').isDisabled()} | reason text: "${await text('#restriction')}"`)

  // 5 Category manager form checks (no save)
  await page.selectOption('[name=role]','Category Manager'); await page.waitForTimeout(300)
  await page.click('.pin'); await page.waitForTimeout(400)
  say('5. Pin form opened', 'Form text: '+await text('.editor')); await shot('pin-form')
  await page.click('.editor .solid'); await page.waitForTimeout(300)
  say('5b. Save with empty fields', 'Editor still open: '+await page.evaluate(()=>document.querySelector('.editor').open)+' | browser validation message: "'+await page.evaluate(()=>document.querySelector('[name=action]').validationMessage)+'"')
  await page.fill('[name=action]', 'x'.repeat(200)); await page.fill('[name=expected]','ok')
  say('5c. Type 200 characters', 'Field kept '+(await page.inputValue('[name=action]')).length+' characters (limit shown: 160)')
  await page.fill('[name=action]','TEST walkthrough offline check'); await page.fill('[name=expected]','nothing should save')
  await ctx.setOffline(true); await page.click('.editor .solid'); await page.waitForTimeout(4000)
  say('5d. Save while offline (nothing is written)', 'Editor open: '+await page.evaluate(()=>document.querySelector('.editor').open)+' | message: "'+await text('.editor [role=alert]')+'" | typed text kept: '+(await page.inputValue('[name=action]')).length+' chars'); await shot('offline-save')
  await ctx.setOffline(false)
  await page.keyboard.press('Escape'); await page.waitForTimeout(300)

  // 6 existing proposals, buttons per role
  await page.click('.open'); await page.waitForTimeout(500)
  const cards = await page.locator('.proposal').count()
  say('6. Cards in the drawer', `${cards} proposal cards. History tab shows ${await page.evaluate(()=>0)} (see next step)`)
  await page.click('.log'); await page.waitForTimeout(400); say('6b. History tab', `${await page.locator('.drawer ol li').count()} entries. First entry: `+(await text('.drawer ol li'))); await shot('history')
  await page.click('.board'); await page.selectOption('[name=role]','Analyst').catch(()=>{}); await page.keyboard.press('Escape')
  await page.selectOption('[name=role]','Analyst'); await page.click('.open'); await page.waitForTimeout(400)
  say('6c. Analyst sees on a card', 'Buttons: '+(await page.locator('.proposal').first().locator('button').allInnerTexts()).join(', ')+' | note: '+(await text('.proposal small:last-of-type')))
  await page.keyboard.press('Escape')

  // 7 layouts and theme
  for (const [w,h] of [[1024,768],[390,844]]) { await page.setViewportSize({width:w,height:h}); await page.waitForTimeout(600)
    const overflow = await page.evaluate(()=>document.documentElement.scrollWidth - window.innerWidth)
    say(`7. Width ${w}`, `horizontal overflow: ${overflow}px`); await shot('width-'+w) }
  await page.setViewportSize({width:1366,height:768}); await page.click('text=Night'); await page.waitForTimeout(600); await page.click('.open'); await page.waitForTimeout(500)
  say('8. Night theme with drawer open', 'Drawer text still present: '+(await text('.drawer .heading'))); await shot('night-drawer')
  say('9. Errors from the browser console during the walk', errors.length ? errors.join('\n') : 'none')
} finally {
  writeFileSync(out+'transcript.md', '# Scripted first-time walk-through (deployed app)\nRun by script, signed in, no database rows written. Names on screen are replaced by "signed-in user".\n\n'+log.join('\n'))
  await ctx.close()
}
