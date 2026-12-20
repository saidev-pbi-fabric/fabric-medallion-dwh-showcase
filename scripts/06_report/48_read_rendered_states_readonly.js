/*
48_read_rendered_states_readonly.js
What:     Opens the Summary page of a Fabric report in Edge, sets the slicers to each test state
          (2013 All, 2012 All, 2013 United States), and prints the text of the four KPI cards
          as the report renders it. Read only: it changes slicers in the browser view only,
          nothing is saved to the report.
Needs:    Node with playwright (set NODE_PATH to the playwright-runner node_modules); Edge profile
          ~/.pbi-automation-profile signed in; config.local.json in the repo root.
Run:      node scripts/06_report/48_read_rendered_states_readonly.js <report id> <out folder>
Expected: one JSON line per state with the card texts, and a screenshot per state in the out folder.
*/
const { chromium } = require('playwright');
const fs = require('fs');
const [reportId, outDir] = process.argv.slice(2);
if (!reportId || !outDir) { console.log('usage: node 48_... <report id> <out folder>'); process.exit(1); }
const cfg = JSON.parse(fs.readFileSync('config.local.json', 'utf8'));
const url = `https://app.powerbi.com/groups/${cfg.workspace_id}/reports/${reportId}/summary?experience=power-bi`;
fs.mkdirSync(outDir, { recursive: true });

async function cards(p) {
  return p.evaluate(() => [...document.querySelectorAll('visual-container')]
    .map(v => v.innerText.replace(/\s+/g, ' ').trim()).filter(t => /^(Sales|Orders|Buyers|Sales per Order) /.test(t)));
}
// The slicers are multi-select: each click toggles one option, so one call clicks a list of options in order.
async function toggle(p, idx, options) {
  await p.locator('.slicer-dropdown-menu').nth(idx).click({ timeout: 15000 });
  await p.waitForTimeout(2000);
  for (const option of options) {
    await p.locator('span.slicerText:visible').filter({ hasText: new RegExp(`^${option}$`) }).first().click({ timeout: 15000 });
    await p.waitForTimeout(1500);
  }
  const shown = await p.locator('.slicer-restatement').nth(idx).innerText();
  await p.keyboard.press('Escape');
  await p.mouse.click(5, 5);
  await p.waitForTimeout(6000);
  return shown;
}

(async () => {
  const ctx = await chromium.launchPersistentContext('<HOME>/.pbi-automation-profile',
    { channel: 'msedge', headless: true, viewport: { width: 1366, height: 900 } });
  const p = await ctx.newPage();
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(15000);
  const res = {};
  res['2013 All'] = await cards(p); await p.screenshot({ path: `${outDir}/s1_2013_all.png` });
  console.log('year slicer shows:', await toggle(p, 0, ['2012', '2013']));
  res['2012 All'] = await cards(p); await p.screenshot({ path: `${outDir}/s2_2012_all.png` });
  console.log('year slicer shows:', await toggle(p, 0, ['2013', '2012']));
  console.log('country slicer shows:', await toggle(p, 1, ['United States']));
  res['2013 United States'] = await cards(p); await p.screenshot({ path: `${outDir}/s3_2013_us.png` });
  for (const k of Object.keys(res)) console.log(JSON.stringify({ state: k, cards: res[k] }));
  await ctx.close();
})();
