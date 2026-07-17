# Playwright Dark-Mode Screenshot Capture

Exact technique for capturing dark-mode screenshots of web pages (GitHub repos, docs, landing pages) for use in banner composites.

## Prerequisites

- Playwright installed: `npm install playwright` (in /tmp or project dir)
- Google Chrome installed on macOS: `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`

## The critical setting: `colorScheme: 'dark'`

GitHub and most modern websites respect the browser's color scheme preference. Without `colorScheme: 'dark'`, GitHub renders in light mode, which looks inconsistent in a dark banner.

```javascript
const context = await browser.newContext({
  viewport: { width: 1280, height: 800 },
  deviceScaleFactor: 2,
  colorScheme: 'dark'    // THIS IS CRITICAL
});
```

## Full script template

```javascript
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const browser = await chromium.launch({
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    headless: true
  });

  const context = await browser.newContext({
    viewport: { width: 1280, height: 800 },
    deviceScaleFactor: 2,
    colorScheme: 'dark'
  });
  const page = await context.newPage();

  try {
    await page.goto('https://github.com/owner/repo', {
      waitUntil: 'domcontentloaded',
      timeout: 60000
    });
    await page.waitForTimeout(4000);

    // Remove cookie/consent banners
    await page.evaluate(() => {
      const selectors = [
        '[class*="cookie"]', '[class*="consent"]', '[class*="banner"]',
        '[id*="cookie"]', '[id*="consent"]', '[id*="banner"]',
        '.js-cookie-banner', '.cc-window', '.cc-banner',
        '[aria-label*="cookie"]', '[data-testid="cookie-banner"]'
      ];
      selectors.forEach(s => document.querySelectorAll(s).forEach(el => el.remove()));
    });
    await page.waitForTimeout(500);

    // Screenshot the top portion (repo header + file list)
    await page.screenshot({
      path: '/tmp/screenshot.png',
      clip: { x: 0, y: 0, width: 1280, height: 800 }
    });
    console.log('Saved: /tmp/screenshot.png');
  } catch(e) {
    console.log('Error: ' + e.message);
  }

  await context.close();
  await browser.close();
})();
```

## Screenshotting HTML composites at exact dimensions

For the final banner (the HTML file with headline + screenshot + footer), use a different viewport matching the target banner size:

```javascript
const context = await browser.newContext({
  viewport: { width: 1250, height: 1000 },
  deviceScaleFactor: 2    // 2x for retina quality
});
const page = await context.newPage();

await page.goto('file://' + path.join(mediaDir, 'banner.html'), {
  waitUntil: 'networkidle'
});
await page.waitForTimeout(1000);
await page.screenshot({
  path: outputPath,
  clip: { x: 0, y: 0, width: 1250, height: 1000 }
});
```

The screenshot IS the final banner. No further cropping needed. The viewport matches the body dimensions exactly.

## Common pitfalls

1. **Light mode screenshot:** forgot `colorScheme: 'dark'` in the context. Always include it.
2. **Cookie banner covering content:** the `page.evaluate()` removal step is mandatory. Without it, GitHub's cookie banner covers the repo header.
3. **Page not fully loaded:** `waitUntil: 'domcontentloaded'` fires early. The 4-second `waitForTimeout` is needed for GitHub's dynamic content (star count, file list, README preview).
4. **Playwright module not found:** run `npm install playwright` in /tmp first. The module is not globally installed.
5. **Chrome path wrong on non-macOS:** the `executablePath` is macOS-specific. On Linux, use the system Chrome or Chromium path.

## Verifying screenshot quality

After capturing, always verify with `vision_analyze`:
- Is the repo name visible?
- Are stars and description visible?
- Is the file list visible?
- Is anything cut off at the edges?
- Is any text overlapping?

If the screenshot fails verification, do NOT use it. Generate a Higgsfield mock-up instead.
