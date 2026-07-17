# 2K Centered Banner QA

Use this checklist after rendering every social banner and before upload.

## Output and layout

- Final PNG is exactly 2500×2000 pixels for a 5:4 LinkedIn banner.
- Composition was rendered natively at 2500×2000, not enlarged from 1250×1000.
- Brand mark is centered, proportional, and unmodified.
- Hook is horizontally centered at the top and visually balanced across lines.
- Headline, proof frame, fact chips, and footer have clear separation.
- Nothing clips, overlaps, or touches the frame edge.

## Hook test

A reviewer should understand all three within 2 seconds:

1. Who the banner is for.
2. What problem the resource solves.
3. What concrete value or outcome is included.

Reject coded labels and context-dependent slogans. Prefer explicit transformations:

- Weak: `Your media buyer just got 33 new skills.`
- Strong: `Fix Your Ads Across 12 Platforms With 33 Free Audit Tools`
- Weak: `August 2 changes the AI ad checklist.`
- Strong: `Check Every AI Ad for Disclosure Gaps Before August 2`
- Weak: `These 10 run the growth loop.`
- Strong: `Start With These 10 Claude Skills to Build Your D2C Growth Loop`

## Palette and branding

- Claude, Codex, skills, agents, and AI workflow content: near-black, warm ivory, Anthropic terracotta, original Claude logo.
- Pure-ad creative without a workflow or skills connection: extract colors from the user's supplied palette image. Do not guess before receiving it.
- Never use a MagicFit logo, wordmark, default green palette, or footer branding unless explicitly requested.
- Keep all third-party brand marks in original colors and proportions.

## GPT Image 2 mockup workflow

1. Generate only the unbranded physical visual with `gpt_image_2` at `--resolution 2k`.
2. Prompt for one concrete metaphor, realistic materials, camera angle, depth, lighting, and negative space.
3. Prohibit text, letters, logos, brand marks, dashboards, charts, neon, purple gradients, and skewed geometry.
4. Inspect the raw source for realism, malformed objects, fake writing, and crop suitability.
5. Composite typography, logos, chips, CTA, and identity in HTML at 2500×2000.
6. Inspect the final composite again.

## Proof variant QA

- Capture public source pages in a separate logged-out browser context at 2560×1600 or larger.
- Use dark mode for GitHub and docs.
- Ensure source numbers and claims do not conflict within the visible crop.
- If the screenshot contains a contradiction or stale section, crop it out and add a proof layer built from the verified resource content.
- Do not use screenshots of another creator's social post.

## Delivery

- Upload every option to public hosting.
- HEAD each URL and confirm HTTP 200 and the expected content type.
- Share clearly labeled clickable links, never only local files or attachments.
- Stop at the human review gate. Do not schedule or publish until approved.
