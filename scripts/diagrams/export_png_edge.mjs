// What: exports an Archify HTML diagram to a PNG with Microsoft Edge (Playwright, channel msedge).
// Prerequisites: apps/bundle-explorer/node_modules has playwright-core; Edge is installed.
// Run: node scripts/diagrams/export_png_edge.mjs <diagram.html> <out.png> [cropHeight]
// Expected output: "wrote <out.png> <width>x<height>" and no horizontal scroll reported.
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import path from 'node:path';

const require = createRequire(path.resolve('apps/bundle-explorer/package.json'));
const { chromium } = require('playwright-core');

const [html, out, crop] = process.argv.slice(2);
if (!html || !out) throw new Error('usage: export_png_edge.mjs <diagram.html> <out.png>');

const browser = await chromium.launch({ channel: 'msedge' });
const page = await browser.newPage({ viewport: { width: 1366, height: 900 }, deviceScaleFactor: 1 });
await page.emulateMedia({ reducedMotion: 'reduce', colorScheme: 'light' });
await page.goto(pathToFileURL(path.resolve(html)).href);
await page.waitForTimeout(1500);
const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
await page.screenshot(crop ? { path: out, fullPage: true, clip: { x: 0, y: 0, width: 1366, height: Number(crop) } } : { path: out, fullPage: true });
const size = await page.evaluate(() => `${document.documentElement.scrollWidth}x${document.documentElement.scrollHeight}`);
console.log(`wrote ${out} ${size} horizontalScroll=${overflow}`);
await browser.close();
