# Banner Design: Templates and Workflow

## Dark mode is the standard (all categories)

All banners use a dark background (#0a0e13 or #0d1117), light text (#e6e8eb), green accents (#c7dc79 for MagicFit green, #3fb950 for terminal green), and amber (#e3b341) for code/monospace elements. This applies to ALL categories including A/B/C. The previous light-background (#fbfaf7) standard is retired. Brand logos always keep their original colors (Claude coral #D97757, never recolored).

## The proof layer rule (learned the hard way)

Categories A/B/C banners MUST embed a real screenshot as the primary visual element. A banner that is only text cards with descriptions is REJECTED. The banner is: headline + real screenshot (dominant) + minimal caption + footer. No text card grids.

This was learned when a user rejected 3 banners in a row that used a 2x2 or 2x3 grid of text cards with numbered headings and descriptions. The user said: "too verbose with so much text and nothing and no graphic of the repo, the skill file, the resource or the lead magnet in it."

## Never screenshot someone else's post

Using another creator's tweet or LinkedIn post as the embedded screenshot makes the post look like a ripoff. Instead: use their content as INSPIRATION, find/bundle real skills or resources we can claim as ours, then screenshot THOSE skills from wherever we sourced them (GitHub, docs, etc.). The embedded screenshot must always show something WE built or curated.

This was learned when a Cat B banner embedded screenshots of @rom1trs's tweets about viral ad cloning. The user said: "you basically took a screenshot of somebody else's post, which obviously I cannot post because it would look like a ripoff."

## Two banner options per approved post

When a post idea is approved, generate TWO banner variants and present both for review:
- **Option 1 (fully generated, no screenshot):** A designed banner generated entirely via Higgsfield GPT Image 2 (or Nano Banana 2 / Seedance 2.0). The archetype drives the prompt: handwritten notebook, editorial guide, tool lockup, dark infographic, etc. No screenshot embedded. Farooq's photo composited in afterward (models mangle real faces).
- **Option 2 (screenshot inside a generated image):** Capture a real screenshot of the repo, skill file, docs page, or resource, then feed it as a reference image to Higgsfield GPT Image 2 (image-to-image / edit mode, `--image ./screenshot.png`). The model composites the screenshot into a designed banner where the screenshot looks embedded, styled, and integrated (inside a laptop screen, phone frame, tilted card, collage). The raw screenshot pasted into HTML is no longer the primary method.

Note: The earlier attempt at "representative graphic" banners via the built-in image_generate tool (FLUX 2 Klein 9B) was rejected as "very bad and very boring." Higgsfield GPT Image 2 with archetype-driven prompts produces much higher quality. If the Higgsfield API is down, fall back to HTML composites with raw screenshots in styled frames.

## Mock-up design philosophy (critical)

Mock-ups must be over-the-top and scroll-stopping, but minimal in execution. Not cluttered, not busy. One dominant visual element that hits you instantly. Pointy, punchy, creative. Design from the CORE CONCEPT of the content, not from a template. Ask: what is the single most powerful visual metaphor for this content? Then build that into one ultra-realistic image. The idea is to stop the scroll.

AVOID generic dashboards, generic terminals, generic infographics. These look like AI slop. Instead, design a visceral visual metaphor: a cracking phone, a melting ad, a burning candle shaped like a creative, an hourglass with ads draining, a billboard peeling off a wall, a handwritten checklist on a dark desk.

Pitfall: when generating metric dashboards, ensure visual logic is correct. An upward chart in RED with a + sign looks contradictory (up = positive in most minds). Better: avoid complex multi-metric dashboards entirely. Go for a single visceral image instead.

Examples that worked:
- Cracking ad card: a single Meta/Instagram ad creative card shattering like broken glass with red glow from the crack. One dominant element, dark space, cinematic. (Cat B: Creative Fatigue)
- Handwritten checklist: dark wooden desk, cream paper with handwritten 10-item list, pen and coffee cup. Tactile, human, not digital. (Cat C: 10 Workflows)

## What the winning reference banners have in common

Analyzed reference LinkedIn posts (Ivan Falco 2,120 comments, Nicolas Keller 1,204 comments, AI for Paid Ads 21 skills post):
1. A real screenshot or mockup is the dominant visual element (terminal output, docs page, ad platform screenshots, product images)
2. Minimal text - just a headline + the visual + footer
3. The visual IS the proof that the resource exists and is real
4. Source attribution (small caption under the screenshot)

## Dark mode HTML composite skeleton (the common path)

```html
<!doctype html><html><head><meta charset="utf-8"><style>
  *{box-sizing:border-box;margin:0;padding:0}
  body{width:1250px;height:1000px;background:#0a0e13;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;overflow:hidden;display:flex;flex-direction:column}
  .head{padding:36px 70px 0;flex-shrink:0;text-align:center}
  h1{font-size:64px;line-height:1.1;color:#e6e8eb;letter-spacing:-.02em;font-weight:800;max-width:1100px}
  h1 .acc{color:#c7dc79}
  .sub{font-size:18px;line-height:1.45;color:#8a939e;max-width:900px;margin-top:10px}
  .sub .kw{color:#c7dc79;font-weight:600}
  .proof{margin:10px 70px 0;flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;min-height:0;padding-bottom:10px}
  .proof .frame{border:1px solid #22282f;border-radius:14px;overflow:hidden;box-shadow:0 12px 40px -8px rgba(0,0,0,.5);width:1040px;max-height:620px}
  .proof .frame img{width:100%;display:block}
  .caption{text-align:center;font-size:14px;color:#8a939e;margin-top:8px}
  .foot{height:110px;margin:0 70px 40px;background:#11161d;border:1px solid #22282f;border-radius:16px;display:flex;align-items:center;justify-content:space-between;padding:0 32px;flex-shrink:0}
  .cta{display:flex;align-items:center;gap:16px}
  .gift{width:44px;height:44px;border-radius:12px;background:#1a2128;display:flex;align-items:center;justify-content:center}
  .gift svg{width:22px;height:22px;stroke:#c7dc79;fill:none;stroke-width:2}
  .cta .t{font-size:21px;color:#e6e8eb;font-weight:700}
  .cta .t span{color:#c7dc79;background:#1a2128;padding:2px 10px;border-radius:8px}
  .who{display:flex;align-items:center;gap:14px}
  .who .av{width:56px;height:56px;border-radius:50%;border:2px solid #22282f;background:url('farooq.png') center/cover no-repeat}
  .who .nm{font-size:16.5px;font-weight:700;color:#e6e8eb;text-align:right}
  .who .bio{font-size:13px;color:#8a939e}
</style></head><body>
  <div class="head">
    <h1>HEADLINE. <span class="acc">ACCENT PHRASE.</span></h1>
    <div class="sub"><span class="kw">Power keyword</span> one-line subhead with <span class="kw">highlighted keywords.</span></div>
  </div>
  <div class="proof">
    <div class="frame"><img src="file:///path/to/screenshot.png"></div>
    <div class="caption">Source: repo name (stars, date)</div>
  </div>
  <div class="foot">
    <div class="cta"><div class="gift"><svg viewBox="0 0 24 24"><rect x="3" y="8" width="18" height="4"/><rect x="5" y="12" width="14" height="9"/><line x1="12" y1="8" x2="12" y2="21"/><path d="M12 8c-2-4-7-4-7-1s5 1 7 1zm0 0c2-4 7-4 7-1s-5 1-7 1z"/></svg></div><div class="t">Comment "<span>TRIGGER</span>" and I'll send the ASSET</div></div>
    <div class="who"><div><div class="nm">Farooq</div><div class="bio">Building MagicFit | AI Generalist | Marketing Engineer</div></div><div class="av"></div></div>
  </div>
</body></html>
```

Key layout notes:
- Use `display:flex;flex-direction:column` on body so the proof layer (`flex:1`) absorbs leftover vertical space.
- The footer has `margin:0 70px 40px` (40px bottom margin) and the head has `padding:50px 70px 0` (50px top). This creates even top/bottom spacing.
- The proof layer uses `justify-content:center` so the screenshot is vertically centered in the available space.

## GitHub proof-image fallback

When Playwright is unavailable or a standalone headless Chrome process is unstable, use the repository's official OpenGraph image instead of abandoning the proof layer:

1. Open the public GitHub repository in a logged-out managed browser.
2. Read the page metadata with:
   ```javascript
   document.querySelector('meta[property="og:image"]')?.content
   ```
3. Download that public image URL to a local PNG.
4. Embed it in the HTML composite inside a styled proof frame.
5. Check that headline numbers agree with the text visible in the OpenGraph image. Repository directory counts can differ from the public README claim, so prefer the repository's own public description when the banner shows that description.

For rendering local 1250x1000 HTML composites, `agent-browser` is a reliable fallback:

```bash
AB="$HOME/.hermes/node/bin/agent-browser"
"$AB" --session banner-render open "file:///absolute/path/banner.html"
"$AB" --session banner-render set viewport 1250 1000
"$AB" --session banner-render screenshot "/absolute/path/banner.png"
"$AB" --session banner-render close
```

Always verify the output dimensions and run visual QA after rendering.

## Screenshot capture (Playwright)

```javascript
const { chromium } = require('playwright');
const browser = await chromium.launch({
  executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless: true
});
// Force dark mode for GitHub and docs screenshots
const context = await browser.newContext({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 2, colorScheme: 'dark' });
const page = await context.newPage();

// For source screenshots (GitHub repos, docs):
await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
// NOT networkidle - GitHub and X both timeout on networkidle
await page.waitForTimeout(3000);
// Remove cookie banners
await page.evaluate(() => {
  document.querySelectorAll('[class*="cookie"],[class*="consent"],[class*="banner"]').forEach(el => el.remove());
});
// Zoom for legibility - use 1.25, NOT 1.5 (1.5 causes text overlap on GitHub)
await page.evaluate((z) => { document.body.style.zoom = z; }, '1.25');
await page.waitForTimeout(800); // Wait for reflow after zoom
await page.screenshot({ path: outPath, clip: { x: 0, y: 0, width, height } });

// For banner HTML files:
await page.goto('file:///path/to/banner.html', { waitUntil: 'networkidle' });
await page.waitForTimeout(1000);
await page.screenshot({ path: outPath, clip: { x: 0, y: 0, width: 1250, height: 1000 } });
```

Playwright is installed via `npm install playwright` (in /tmp or any project dir). Chrome is at `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.

## Text overlap fix (standard, apply every time)

When zooming a page for screenshots, text overlap can occur because the zoom reflows the layout. The standard fix:
1. Use zoom 1.25, not 1.5 (1.5 causes overlap on GitHub's dense layouts).
2. After applying zoom, wait at least 800ms for the page to reflow.
3. Verify the screenshot with vision_analyze that there is no text overlap.
4. If overlap persists, reduce zoom to 1.0 (native) with a larger viewport width instead.

## Duplicate screenshot pitfall

When embedding two screenshots in one banner (e.g. two GitHub repos side by side), ALWAYS verify the two source URLs are actually different repos before capturing. Copy-pasting the same URL twice (or using the same repo for both sides) produces an identical pair that makes no sense in the banner. This happened when a Cat C banner showed two identical screenshots of the same repo.

## Layout overflow and overlap checklist

Before calling a banner done:
1. Sum the height of every block: head padding (36px) + headline (~70px at 64px font) + sub (~30px) + margin + proof image + caption (~20px) + margin + footer (100px + 36px bottom margin). Total MUST be <= 1000px.
2. Screenshot the banner.
3. **Overlap check (mandatory, use vision_analyze every time before sharing with user):**
   - Does the tagline text overlap with the top of the proof layer (screenshot/image) below it?
   - Does the bottom of the proof layer overlap with the footer bar below it?
   - Is the caption text (if any) fully visible in the gap between proof layer and footer?
   - Is there clear dark background space separating the tagline, proof layer, and footer?
   If ANY overlap is found, fix it BEFORE sharing with the user. Do not share a banner with overlapping elements.
4. **Overlap fix pattern:** When the proof layer frame extends into the footer, add `max-height` to `.proof .frame` (e.g. `max-height:620px` for screenshot banners, `max-height:680px` for generated images) and `padding-bottom:10px` to `.proof`. This constrains the image so it doesn't push into the footer.
5. Verify no em dashes in the text.
6. Verify even spacing: the top margin (above headline) should match the bottom margin (below footer). No extra uneven space.

## Category D (terminal-table, different style)

Category D uses a dark terminal mockup, NOT a screenshot. See the project's `media/compose_audit_stack_banner.html` or `media/compose_outbound_banner.html` for the template. Key elements: Claude starburst logo + "Claude Code" header, big white headline with one fire/shock emoji, two-column skills table with slash-command names, source attribution, prompt-line footer. Same dark palette as all other categories.

## Headline copywriting standard

The hook line must be catchy and scroll-stopping, not explanatory. No AI-like words ("unlock," "elevate," "supercharge," "game-changing," "revolutionize," "transform," "leverage," "seamless," "cutting-edge," "innovative," "empower," "harness"). Sound like an experienced marketing copywriter: punchy, confident, direct, slightly contrarian. Short. Every word earns its place. If the headline reads like a product description, rewrite it.

**Headlines must be specific to the niche.** Never write a headline that could apply to any topic. "Someone open-sourced everything" is too broad, it could be about anything. Spin every headline around the marketing/ad niche and the specific content: "29 agent skills. 10 for marketers." not "Someone open-sourced everything." The audience (performance marketers, D2C founders, GTM leads) should know this is for them within 2 seconds.

## Palette (all dark mode)

- All categories: dark background #0a0e13 or #0d1117
- Text: #e6e8eb (light), #8a939e (muted)
- Accents: #c7dc79 (MagicFit green), #3fb950 (terminal green), #e3b341 (amber)
- Footer card: #11161d with border #22282f
- Brand logos keep original colors (Claude #D97757, never recolored)
