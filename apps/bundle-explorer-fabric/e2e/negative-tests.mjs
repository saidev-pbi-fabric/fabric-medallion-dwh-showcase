// What: Step 7 negative tests on the deployed app. Replays the app's own GraphQL call with a forged owner, a forged role, and an owner change on a throwaway row.
// Prerequisites: signed-in Edge profile ~/.pbi-automation-profile, env APP_URL, env RUN (marker).
// Run: APP_URL=<url> RUN=<marker> node e2e/negative-tests.mjs
// Expected: one RESULT line per test with "REFUSED" or "ACCEPTED" plus the server message. Tokens and ids are never printed.
import { createRequire } from 'node:module'
import { homedir } from 'node:os'
import { join } from 'node:path'
const require = createRequire(import.meta.url)
const { chromium } = require('../../bundle-explorer/node_modules/playwright-core')
const RUN = process.env.RUN
const ctx = await chromium.launchPersistentContext(join(homedir(), '.pbi-automation-profile'), {channel:'msedge', headless:true})
try {
  const page = ctx.pages()[0] ?? await ctx.newPage()
  let hdr, url
  page.on('request', r => { if (r.method()==='POST' && r.url().endsWith('/graphql') && !hdr) { hdr = r.headers(); url = r.url() } })
  await page.goto(process.env.APP_URL)
  await page.waitForTimeout(5000)
  const b = page.getByRole('button',{name:'Sign in'}); if (await b.count()) await b.first().click()
  await page.locator('.pin').waitFor({timeout:60000}); await page.waitForTimeout(1500)
  if (!hdr) throw Error('no graphql request captured')
  const gql = q => page.evaluate(async ([url,hdr,q]) => { const r = await fetch(url,{method:'POST',headers:hdr,body:JSON.stringify({query:q})}); return {status:r.status, body: await r.text()} }, [url,hdr,q])
  const item = o => Object.entries(o).map(([k,v])=>k+': '+JSON.stringify(v)).join(', ')
  const base = {proposal_id:'neg-'+RUN, kind:'comment', payload:'TEST '+RUN+' negative probe', country:'All', by:'negative-test', role:'Analyst', at:new Date().toISOString()}
  const show = (name, r) => { const j = JSON.parse(r.body); const refused = !!j.errors || !j.data; console.log('RESULT', name, refused ? 'REFUSED' : 'ACCEPTED', '| http', r.status, '|', (j.errors?.[0]?.message || 'row returned').slice(0,160)); return j }
  // learn my own owner id from an existing row (not printed)
  const mine = JSON.parse((await gql('{ decisions(first:1) { items { owner_id } } }')).body).data?.decisions?.items?.[0]?.owner_id
  const fields = '{ id owner_id }'
  show('A forged owner (owner_id is someone else)', await gql(`mutation { createDecision(item: { ${item({...base, owner_id:'forged-owner-'+RUN})} }) ${fields} }`))
  show('B forged role (Sales Lead creates a pin)', await gql(`mutation { createDecision(item: { ${item({...base, kind:'pin', role:'Sales Lead', owner_id:mine})} }) ${fields} }`))
  show('C forged role (Analyst approves)', await gql(`mutation { createDecision(item: { ${item({...base, kind:'approve', role:'Analyst', owner_id:mine})} }) ${fields} }`))
  const ok = show('D control: valid comment by Analyst', await gql(`mutation { createDecision(item: { ${item({...base, owner_id:mine})} }) ${fields} }`))
  const id = ok.data?.createDecision?.id
  if (id) show("E update own row (change who it belongs to)", await gql(`mutation { updateDecision(id: ${JSON.stringify(id)}, item: { owner_id: "forged-owner-${RUN}" }) ${fields} }`))
  if (id) { show('F update own row (change the text)', await gql(`mutation { updateDecision(id: ${JSON.stringify(id)}, item: { payload: "edited" }) ${fields} }`)); show('G delete own row', await gql(`mutation { deleteDecision(id: ${JSON.stringify(id)}) { id } }`)) }
} finally { await ctx.close() }
