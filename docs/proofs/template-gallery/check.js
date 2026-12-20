// Checks the gallery in headless Edge. Requires Playwright via NODE_PATH and network access.
// Run: node check.js. Prints JSON and saves viewport and full-page screenshots here.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1366, height: 768 } });
    const consoleErrors = [];
    page.on('console', msg => { if (msg.type() === 'error') consoleErrors.push(msg.text()); });
    page.on('pageerror', error => consoleErrors.push(error.message));
    await page.goto('file:///<repo-root>/docs/report-build/reference/template_gallery.html');
    await page.waitForTimeout(8000);
    const dimensions = await page.evaluate(() => ({ scrollWidth: document.documentElement.scrollWidth, clientWidth: document.documentElement.clientWidth }));
    const visible = () => page.locator('#gallery .card:visible').count();
    const defaultCards = await visible();
    await page.screenshot({ path: path.join(__dirname, 'shot_top.png') });
    await page.evaluate(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 100)); } window.scrollTo(0, document.documentElement.scrollHeight); });
    await page.waitForTimeout(5000);
    const images = await page.locator('#gallery img').evaluateAll(imgs => ({ total: imgs.length, naturalWidthZero: imgs.filter(img => img.naturalWidth === 0).length }));
    await page.getByRole('button', { name: /^Line charts/ }).click();
    const lineChartsCards = await visible();
    await page.locator('button[data-family=all]').click();
    await page.locator('#template-search').fill('kpi');
    const kpiCards = await visible();
    const kpiNames = await page.locator('#gallery .card:visible h2').allTextContents();
    await page.locator('#template-search').clear();
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.screenshot({ path: path.join(__dirname, 'shot_full.png'), fullPage: true });
    console.log(JSON.stringify({ ...dimensions, defaultCards, images, lineChartsCards, kpiCards, kpiNames, consoleErrors }, null, 2));
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });

