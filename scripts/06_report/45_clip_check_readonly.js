/*
 45_clip_check_readonly.js
 What:     Opens one page of a published report in the signed-in Edge profile, in a window of a chosen
           size (default 1175 x 700, which scales the report to about 80 percent like Saidev's screen),
           and checks every text on the page. It prints CLIP when a text sticks out of the box that
           clips it (cut label), and TIGHT when a text sits closer than 6 px to its visual's edge
           (no padding). It also saves a screenshot. Read only.
 Needs:    Node and the pinned Playwright runner (NODE_PATH to its node_modules), the signed-in Edge
           profile (nobody else may use it during the run), config.local.json in the repo root.
 Run:      NODE_PATH=<runner>/node_modules node scripts/06_report/45_clip_check_readonly.js <report id> <page name> <out folder> [width] [height]
 Expected: one line per problem, then "CLIP CHECK: PASS" (no CLIP lines) or "CLIP CHECK: FAIL n".
           TIGHT lines are warnings and do not fail the run. Saves <out folder>/clip.png and clip.json.
*/
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const [reportId, pageName, outDir, w, h] = process.argv.slice(2);
if (!reportId || !pageName || !outDir) { console.error('usage: <report id> <page name> <out folder> [width] [height]'); process.exit(2); }
const cfg = JSON.parse(fs.readFileSync('config.local.json', 'utf8'));
const url = `https://app.powerbi.com/groups/${cfg.workspace_id}/reports/${reportId}/${pageName}?experience=power-bi`;
fs.mkdirSync(outDir, { recursive: true });

(async () => {
  const ctx = await chromium.launchPersistentContext('<HOME>/.pbi-automation-profile',
    { channel: 'msedge', headless: true, viewport: { width: Number(w) || 1175, height: Number(h) || 700 } });
  const p = await ctx.newPage();
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(12000);   // the visuals draw late; a short wait gave a false PASS (2026-12-13)
  let last = '', stable = 0;
  for (let i = 0; i < 60; i++) {
    await p.waitForTimeout(2000);
    const t = await p.evaluate(() => [...document.querySelectorAll('visual-container')].map(v => v.innerText.trim()).join('|'));
    const n = await p.evaluate(() => document.querySelectorAll('visual-container').length);
    if (n > 0 && t === last) stable++; else stable = 0;
    last = t;
    if (stable >= 3) break;
  }
  const seen = await p.evaluate(() => document.querySelectorAll('visual-container').length);
  if (stable < 3 || seen < 8) {   // Codex review 2026-12-13: an empty or unsettled page must not PASS
    console.log(`CLIP CHECK: FAIL (page not ready: ${seen} visuals, stable ${stable})`);
    await ctx.close();
    process.exit(2);
  }
  const findings = await p.evaluate(() => {
    const out = [];
    const box = (v) => {   // the visual-container tag itself has size 0, so use its largest child box
      let best = v.getBoundingClientRect(), area = best.width * best.height;
      for (const e of v.querySelectorAll('*')) { const q = e.getBoundingClientRect(); if (q.width * q.height > area) { best = q; area = q.width * q.height; } }
      return best;
    };
    const clipOf = (node, vc) => {
      let r = box(vc);
      let l = r.left, t = r.top, rt = r.right, b = r.bottom;
      for (let a = node.parentElement; a && a !== vc.parentElement; a = a.parentElement) {
        const o = getComputedStyle(a);
        if (/(hidden|clip|auto|scroll)/.test(o.overflow + o.overflowX + o.overflowY)) {
          const q = a.getBoundingClientRect();
          l = Math.max(l, q.left); t = Math.max(t, q.top); rt = Math.min(rt, q.right); b = Math.min(b, q.bottom);
        }
      }
      return { l, t, r: rt, b };
    };
    for (const vc of document.querySelectorAll('visual-container')) {
      const vr = box(vc);
      if (vr.width < 4 || vr.height < 4) continue;
      const name = (vc.innerText.trim().split('\n')[0] || '(no text)').slice(0, 40);
      const walker = document.createTreeWalker(vc, NodeFilter.SHOW_TEXT);
      let node;
      while ((node = walker.nextNode())) {
        const txt = node.textContent.trim();
        if (!txt) continue;
        const range = document.createRange(); range.selectNodeContents(node);
        const rr = range.getBoundingClientRect();
        if (rr.width < 1 || rr.height < 1) continue;
        const c = clipOf(node, vc);
        const over = { top: c.t - rr.top, bottom: rr.bottom - c.b, left: c.l - rr.left, right: rr.right - c.r };
        const worst = Object.entries(over).sort((x, y) => y[1] - x[1])[0];
        if (worst[1] > 1.5) out.push({ kind: 'CLIP', visual: name, text: txt.slice(0, 30), side: worst[0], px: Math.round(worst[1]) });
        const gap = Math.min(rr.left - vr.left, vr.right - rr.right);
        if (gap < 6 && gap > -1 && vr.width > 120) out.push({ kind: 'TIGHT', visual: name, text: txt.slice(0, 30), side: 'left/right', px: Math.round(gap) });
      }
    }
    return out;
  });
  await p.screenshot({ path: path.join(outDir, 'clip.png') });
  fs.writeFileSync(path.join(outDir, 'clip.json'), JSON.stringify(findings, null, 1));
  for (const f of findings) console.log(`${f.kind}  [${f.visual}] "${f.text}" ${f.side} ${f.px}px`);
  const clips = findings.filter(f => f.kind === 'CLIP').length;
  console.log(clips ? `CLIP CHECK: FAIL ${clips}` : 'CLIP CHECK: PASS');
  await ctx.close();
  process.exit(clips ? 1 : 0);
})().catch(e => { console.error('ERR', String(e).slice(0, 400)); process.exit(1); });
