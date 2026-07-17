#!/usr/bin/env node
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

async function main() {
  const input = process.argv[2];
  const output = process.argv[3];
  const width = Number(process.argv[4] || 2500);
  const height = Number(process.argv[5] || 2000);
  if (!input || !output) {
    throw new Error('Usage: render_html.js INPUT_HTML OUTPUT_PNG [WIDTH] [HEIGHT]');
  }
  const browser = await chromium.launch({
    headless: true,
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  });
  try {
    const page = await browser.newPage({
      viewport: { width, height },
      deviceScaleFactor: 1,
      colorScheme: 'dark',
    });
    await page.goto(pathToFileURL(path.resolve(input)).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.resolve(output), fullPage: false });
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error.stack || String(error));
  process.exit(1);
});
