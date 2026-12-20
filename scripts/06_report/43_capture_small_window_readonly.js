/*
 43_capture_small_window_readonly.js
 What:     Same as script 11 but in a 1175 x 700 window, so the report scales to about 80 percent like on Saidev's screen (2026-12-13). Read only.
           named filter state (set by URL filter), waits until the page is really loaded, then
           saves a 1366 px screenshot and the text of every visual to a folder. Read only.
 Needs:    Node and the pinned Playwright runner (NODE_PATH must point to its node_modules),
           the signed-in Edge profile (nobody else may use it during the run), config.local.json.
 Run:      NODE_PATH=<runner>/node_modules node scripts/06_report/43_capture_small_window_readonly.js <report id> <out folder> [page name, default summary] [states, comma list, default all]
 Expected: one <state>.png and <state>.json per state, and a summary line per state.
           Exit 1 if a page never reaches "ready", shows an error box, or is not the report.
           Also saves <state>_canvas.png (report canvas only) for the side-by-side check.
*/
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const [reportId, outDir, pageArg, statesArg] = process.argv.slice(2);
const page = pageArg || 'summary';
if (!reportId || !outDir) { console.error('usage: <report id> <out folder>'); process.exit(2); }
const cfg = JSON.parse(fs.readFileSync('config.local.json', 'utf8'));
const base = `https://app.powerbi.com/groups/${cfg.workspace_id}/reports/${reportId}/${page}`;
const STATES = page === 'customer-detail' ? {
  customer_AW00012132: "filter=Customer/Customer_x0020_Number eq 'AW00012132'",
  customer_AW00012301: "filter=Customer/Customer_x0020_Number eq 'AW00012301'",
} : {
  default: '',
  year2012: "filter=Date/Year eq 2012",
  australia: "filter=Customer/Country eq 'Australia'",
};
if (statesArg) { for (const k of Object.keys(STATES)) if (!statesArg.split(",").includes(k)) delete STATES[k]; }
fs.mkdirSync(outDir, { recursive: true });

(async () => {
  const ctx = await chromium.launchPersistentContext('<HOME>/.pbi-automation-profile',
    { channel: 'msedge', headless: true, viewport: { width: 1175, height: 700 } });
  let failed = false;
  for (const [state, q] of Object.entries(STATES)) {
    const p = await ctx.newPage();
    const url = q ? `${base}?${encodeURI(q)}&experience=power-bi` : `${base}?experience=power-bi`;
    let reason = '';
    for (let attempt = 0; attempt < 3; attempt++) {
      await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
      await p.waitForTimeout(6000);
      // Power BI refuses a report when 20 items are open in its left menu (found 2026-12-12).
      // Close the open items (menu state only, no report changes), then try once more.
      const limit = await p.getByText('Only 20 items can be opened', { exact: false }).count();
      if (!limit) { reason = ''; break; }
      reason = 'Power BI open-item limit (20) reached';
      await p.getByRole('button', { name: 'OK' }).click().catch(() => {});
      // Each open item is a "navbar-item" button followed by a "close-button". First try: close
      // only our own zz_test_ items (never other shortcuts). If the limit stays, the run fails.
      const n = await p.evaluate((onlyTest) => {
        let c = 0;
        for (const b of [...document.querySelectorAll('button.close-button')]) {
          const label = (b.previousElementSibling && b.previousElementSibling.getAttribute('aria-label')) || '';
          if (onlyTest && !label.startsWith('zz_test_')) continue;
          b.click(); c++;
        }
        return c;
      }, true);
      console.log(`${state}: closed ${n} open menu items, retrying`);
    }
    let last = '', stable = 0, ready = false;
    for (let i = 0; i < 60 && !reason; i++) {           // up to about 2 minutes
      await p.waitForTimeout(2000);
      const err = await p.getByText(/Unable to open|can't display|Something went wrong/i).count();
      if (err) { reason = 'error message on page'; break; }
      const info = await p.evaluate(() => {
        const vcs = [...document.querySelectorAll('visual-container')];
        // the page-wide 'spinner-background' element is always shown, so it is not a signal.
        return { n: vcs.length, spin: 0, text: vcs.map(v => v.innerText.trim()).join('|') };
      });
      if (info.n > 0 && info.spin === 0 && info.text === last) { stable++; } else { stable = 0; }
      last = info.text;
      if (stable >= 3 && info.n > 0) { ready = true; break; }
    }
    const visuals = await p.evaluate(() => [...document.querySelectorAll('visual-container')].map(v => {
      const r = (v.querySelector('visual-container-component') || v).getBoundingClientRect();
      const t = v.querySelector('[aria-label]');
      return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
               aria: t ? t.getAttribute('aria-label') : '', text: v.innerText.trim() };
    }));
    const sideways = await p.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth);
    if (!p.url().includes(reportId)) { reason = reason || 'browser is not on the report page'; }
    if (!reason && !ready) { reason = 'page never settled with visuals'; }
    if (reason) ready = false;
    await p.screenshot({ path: path.join(outDir, `${state}.png`) });
    // Report canvas only (for side-by-side with the HTML), when the canvas element is found.
    const canvas = p.locator('.displayArea, [class*="displayArea"]').first();
    let canvasBox = null;
    if (ready && await canvas.count()) {
      canvasBox = await canvas.boundingBox();
      await canvas.screenshot({ path: path.join(outDir, `${state}_canvas.png`) });
    }
    fs.writeFileSync(path.join(outDir, `${state}.json`), JSON.stringify({ state, url: p.url(), ready, reason, canvasBox, sideways, visuals }, null, 1));
    console.log(`${state}: ready=${ready}${reason ? ' FAIL: ' + reason : ''} visuals=${visuals.length} canvas=${canvasBox ? Math.round(canvasBox.width) + 'x' + Math.round(canvasBox.height) : 'none'} sideways=${sideways}`);
    if (!ready) failed = true;
    await p.close();
  }
  await ctx.close();
  process.exit(failed ? 1 : 0);
})().catch(e => { console.error('ERR', String(e).slice(0, 400)); process.exit(1); });
