// What: opens the pipeline editor in Edge (saved sign-in profile) and saves a screenshot. Read only.
// Prereq: Playwright installed, Edge profile at ~/.pbi-automation-profile already signed in.
// Run: node scripts/07_orchestration/02_screenshot_pipeline_readonly.js <out.png>
// Output: a PNG of the pipeline editor and the page title in the console.
const { chromium } = require('playwright');
const out = process.argv[2];
const url = 'https://app.fabric.microsoft.com/groups/<WORKSPACE_ID>/pipelines/<PIPELINE_ID>?experience=fabric-developer';
(async () => {
  const ctx = await chromium.launchPersistentContext('<HOME>/.pbi-automation-profile',
    { channel: 'msedge', headless: true, viewport: { width: 1500, height: 900 } });
  const page = ctx.pages()[0] || await ctx.newPage();
  await page.goto(url, { waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(25000);
  console.log('title:', await page.title(), '| url:', page.url());
  await page.screenshot({ path: out });
  await ctx.close();
})();
