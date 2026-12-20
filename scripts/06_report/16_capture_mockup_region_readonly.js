/*
 16_capture_mockup_region_readonly.js
 What:     Opens the HTML mock-up in headless Edge and saves a picture of one region of one page
           canvas (1280 x 720 px), so a layer can be compared with the same area of the report.
           Read only: it writes only the output picture.
 Needs:    Node, the pinned Playwright runner (NODE_PATH must point to its node_modules), Edge.
 Run:      NODE_PATH=<runner>/node_modules node scripts/06_report/16_capture_mockup_region_readonly.js <page 1-4> <x> <y> <w> <h> <out.png>
           Example (layer 1 title bar): ... 1 0 0 1280 60 docs/report-build/layers/01_page-frame/html_title-bar.png
 Expected: "saved <out.png> (<w> x <h> canvas px)". Exit 1 if the canvas is not found.
*/
const { chromium } = require('playwright');
const path = require('path');
const { pathToFileURL } = require('url');

(async () => {
  const [pageNo, x, y, w, h, out] = process.argv.slice(2);
  if (!out) { console.error('usage: <page 1-4> <x> <y> <w> <h> <out.png>'); process.exit(2); }
  const file = path.resolve('docs/mockups/sales_review_mockup.html');
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(file).href);
  const canvas = page.locator(`#p${pageNo} .canvas`).first();
  if (await canvas.count() === 0) { console.error('canvas not found'); await browser.close(); process.exit(1); }
  await canvas.scrollIntoViewIfNeeded();
  const box = await canvas.boundingBox();
  // The canvas has a 1 px border: canvas px 0 sits 1 px inside the box.
  await page.screenshot({ path: out, clip: { x: box.x + 1 + Number(x), y: box.y + 1 + Number(y), width: Number(w), height: Number(h) } });
  console.log(`saved ${out} (${w} x ${h} canvas px)`);
  await browser.close();
})();
