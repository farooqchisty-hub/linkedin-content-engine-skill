---
version: 1.2.0
name: social-media-banners
description: |
  Design and generate premium social media assets for LinkedIn, X, and Instagram.
  Produces a functional proof composite, an ultra-realistic image composite, and,
  when motion adds proof, a storyboarded 5:4 Higgsfield video. Enforces protected
  headline spacing, zero accidental overlap, studio-minimal art direction, strong
  before/after claim fidelity, native 2500×2000 stills, and public review links.
argument-hint: "[post-topic or banner-spec]"
allowed-tools: Bash, Read, Write
---

# Social Media Banner Generation

Create scroll-stopping, studio-quality assets for social media posts. Use a three-variation system when motion materially improves the proof.

## When to use

- Daily content pipeline needs review assets
- One-off post needs a banner, proof graphic, generated image, or sample video
- User asks for a "banner", "cover image", "post graphic", "media asset", or motion example

## The three-variation system

For every applicable post, produce:

1. **Variation 1, screenshot or evidence:** A clean high-resolution screenshot of the repo, docs, skill file, resource, UI, framework, or workflow proof. Embed it in a minimal HTML composite with a centered headline and footer. The proof must be load-bearing, not decorative.
2. **Variation 2, ultra-realistic image:** One real-world, tactile, optically plausible core visual generated with Higgsfield GPT Image 2 at native 2K, then composited into the same HTML system. Generate no text or logos inside the raster. Add accurate typography and branding afterward.
3. **Variation 3, video when justified:** A storyboarded Higgsfield video whose movement materially proves or dramatizes the post claim. Deliver at 5:4 landscape. If the model lacks 5:4, generate crop-safe in the nearest supported ratio and deliberately crop the final.

Read the post, lead magnet, and originating resource before concepting. Reuse or adapt relevant source prompts, skills, examples, and visual metaphors. Omit video only when it would be decorative, generic, or unable to represent the claim honestly, and state why.

Present every completed variation as a clearly labeled clickable public URL before scheduling.

## Design standards (non-negotiable)

- **Dimensions:** 2500×2000 pixels, 5:4 landscape. Render the final HTML composition natively at this size. Never upscale a 1250×1000 raster.
- **Dark mode:** background #0a0e13 or #0d1117. All categories.
- **Palette routing:** For skills, Claude Code, Codex, agents, and AI workflow content, use the Claude/Anthropic palette: terracotta #D97757, warm ivory, near-black, and the original Claude logo. For pure-ad creative content with no skills or workflow connection, extract the palette from the user's supplied reference image. Do not invent that palette before the image is available, and never default to MagicFit green.
- **Top-centered hook:** The headline must be horizontally centered at the top center. Never left-align it.
- **Hooks must be explicit value promises.** The audience should understand the problem, action, and payoff within 2 seconds. Avoid coded labels such as "Ad factory" or "10 PROMPTS" as full headlines.
- **Headline size:** use approximately 120 to 132px at 2500×2000. The headline is the largest text element.
- **Headline copywriting:** write human, action-oriented, problem-solving hooks. Prefer concrete audience, problem, and outcome language such as "Fix Your Ads Across 12 Platforms With 33 Free Audit Tools" or "Start With These 10 Claude Skills to Build Your D2C Growth Loop." Avoid vague slogans and AI-like words such as "unlock", "elevate", "supercharge", "game-changing", "revolutionize", "transform", "leverage", "seamless", "cutting-edge", "innovative", "empower", and "harness".
- **No tagline.** The headline carries the full weight. Use only headline, proof or visual, meaningful fact chips, and footer.
- **Claude branding:** On Claude, skills, and workflow posts, place the original Claude logo at the top center without skew, recoloring, or AI regeneration. Use a warm ivory backing only when needed for contrast.
- **No MagicFit branding:** Never use the MagicFit logo, MagicFit wordmark, MagicFit-green default palette, or MagicFit footer branding unless the user explicitly reverses this rule.
- **No source URLs on banners.** Never print GitHub URLs or source links on the creative.
- **No em dashes or en dashes** anywhere. Use commas, colons, periods, or hyphens.
- **Footer:** gift icon and CTA on the left; creator photo, name, and role on the right. Do not include MagicFit in the title. Keep spacing balanced and verify that the footer is fully visible.
- **Protected headline spacing:** leave 2.5x to 3x the normal body line-height between the headline block and the hero or proof block. Keep this as empty negative space. No accent shape, line, image, or card may enter it.
- **Zero accidental overlap:** calculate or inspect bounding boxes for headline, proof, image, logo, CTA, creator identity, shapes, and decorations. They must not intersect unless a photographic crop is intentional and remains outside all text safe zones. Inspect the rendered pixels before delivery.
- **Studio minimalism:** use one focal point and at most one purposeful accent device. Delete empty callout pills, decorative connector paths, ornamental grids, floating cards, repeated outlines, and background objects that do not carry information.
- **Edgy through art direction:** make the work in-your-face through oversized scale, decisive crop, contrast, unexpected physical metaphor, directional light, and bold color blocking. Never use clutter or excessive detail as a substitute for edge.
- **Even spacing:** preserve equal safe margins and clear separation between headline, proof, and footer. The image must never feel glued to the heading.
- **No fake evidence:** chips, labels, and callouts must contain necessary verified information. Empty pills and decorative microcopy are prohibited.
- **Brand logos:** keep original colors and proportions. Never recolor, skew, or regenerate them.

## Method A: HTML/CSS composite screenshot

Use when the post is about a specific repo, docs page, or skill file.

1. **Capture the screenshot** in a separate logged-out browser context:
   - Set dark color scheme before navigation
   - Use a 2560×1600 viewport or larger
   - Remove cookie or consent overlays
   - Wait for the full page to settle
   - Capture the repository header, description, and useful proof content
   - Verify every visible word, edge, and number; crop out contradictory or stale source claims

2. **Build the HTML composite:**
   - Fixed body: `width:2500px; height:2000px; overflow:hidden; display:flex; flex-direction:column`
   - Structure: top-centered brand and headline, load-bearing proof frame, meaningful fact chips when useful, and footer
   - Use approximately 120 to 132px headline text with balanced wrapping
   - Keep proof and footer in separate fixed regions with breathing room

3. **Render the HTML natively** at a 2500×2000 viewport. Do not render at 1250×1000 and upscale.

4. **Run the alignment and overlap check** before sharing:
   - Confirm the hook is mathematically and visually centered at the top
   - Confirm the logo is not skewed and preserves original proportions
   - Confirm the proof layer does not overlap the headline or footer
   - Confirm every chip, CTA, identity element, and screenshot edge is visible
   - Confirm the headline clearly states the problem and payoff without requiring post context
   - Confirm there is no MagicFit logo or branding
   - If any check fails, revise, rerender, and recheck

See `references/playwright-dark-screenshots.md` for screenshot capture patterns and `references/2k-centered-banner-qa.md` for the final QA checklist.

## Method B: Higgsfield GPT Image 2 generated mock-up

Use for the premium generated option.

1. **Design from the core problem and value**, not from a reusable dashboard template. Pick one physical metaphor that instantly communicates what the resource does.
   - Ad auditing: a real campaign contact sheet under forensic inspection
   - Disclosure preflight: creative passing through a precision inspection gate
   - Skills workflow: physical cards connected into one complete operating loop
   - Favor believable paper, metal, glass, thread, studio tools, dimensional lighting, and editorial product photography
   - Avoid generic dashboards, floating UI, flat grids, neon, purple gradients, fake text, and distorted geometry

2. **Generate the unbranded visual with Higgsfield GPT Image 2:**
   ```bash
   ~/.local/bin/hf generate create gpt_image_2 --prompt "..." --aspect_ratio 4:3 --resolution 2k --wait --wait-timeout 20m --json
   ```
   - State the core metaphor, camera angle, composition, materials, lighting, palette, depth, and negative space
   - Explicitly prohibit text, letters, logos, brand marks, dashboards, charts, and skewed geometry
   - Use `--aspect_ratio 4:3`, then crop inside the 5:4 HTML proof frame
   - Verify the returned source dimensions and inspect the generated raster before compositing
   - **Define measurable visual invariants before generation:** exact object count, required state, blocked or empty region, contact points, and physical mechanism. Examples: exactly 10 visible links in one closed loop, exactly 12 inputs behind a locked gate with an empty output, or exactly 7 pins with 6 seated and 1 raised. Count and inspect these invariants on the generated raster. For any continuous object such as a cord, ribbon, chain, pipe, path, or loop, trace it end to end in the pixels and verify every connection and turn is visibly unbroken. Multiple aligned segments do not satisfy a continuity requirement. Regenerate when any required connection, count, state, shadow, intersection, or mechanism is wrong; never hide a failed invariant with cropping or typography. Cropping can remove irrelevant edge clutter, but it cannot repair missing connectivity, duplicate objects, impossible physics, or an incorrect count.
   - Do not substitute FLUX or another model unless the user explicitly approves it

3. **Composite at 2500×2000:** add the top-centered hook, original brand logo, fact chips, CTA, creator photo, and identity in HTML. Never ask the image model to render final typography or real logos.

4. **Run visual QA twice:** first on the generated source for realism and distortion, then on the final composite for alignment, clipping, clarity, palette, branding, and dimensions.

See `references/higgsfield-banner-generation.md` for retry patterns, no-sudo install, and JSON parsing.

## Before and after workflow

Do not treat before and after as two equally polished product photos. The visual must prove a transformation.

1. **Write the claim in testable visual terms.** What must the viewer understand without reading the post?
2. **Simplify the before.** Use a plain, functional, believable baseline with neutral lighting and no theatrical styling.
3. **Choose a proof mechanism for the after.** The transformation may be physical realism, environmental integration, material behavior, scale, motion, wear, interaction, or another concrete visual consequence.
4. **Anchor reality.** Specify materials, gravity, surface response, reflections, cast shadows, contact points, human scale, lens, depth of field, and plausible imperfections.
5. **Art-direct the reveal.** Define a single dominant subject, decisive camera angle, dramatic but believable lighting, and one unexpected real-world element that makes the change feel impossible to ignore.
6. **Add exclusions.** Ban floating objects, synthetic plastic texture, ornamental circuitry, generic dashboards, repeated decorative cards, unreadable labels, fake text, and impossible physics.
7. **Generate multiple candidates.** Reject any after that merely looks cleaner or more expensive. Keep only an image that makes the exact claim self-evident and dramatically stronger.
8. **Composite the comparison.** Keep the before smaller and quieter. Give the after more scale and visual energy. Never let comparison labels or dividers touch the images or headline.

If no candidate can prove the claim, abandon the before/after format and use a single high-impact proof image.

## Method C: Higgsfield video variation

Use only when motion adds evidence or demonstrates the concept more honestly than a still.

1. Read the post, lead magnet, and source resource. Extract relevant prompts, skills, workflows, and examples.
2. Write the one-sentence claim the motion must prove.
3. Choose one visual metaphor and one register: punchy ad or cinematic/filmic.
4. Create a 3 to 5 shot storyboard with opening keyframe, proof beat, escalation, reveal, and closing hold. For each shot define subject/action, camera angle and movement, duration, transition, audio cue, and the new evidence it contributes.
5. Art-direct a strong crop-safe start image first. The first second must stop the scroll.
6. Translate the storyboard shot by shot into the Higgsfield prompt. Include believable physics, materials, camera behavior, continuity notes, and a negative prompt.
7. Generate in the nearest supported landscape ratio with all critical action inside a 5:4 safe area.
8. Crop the final deliberately to 5:4 landscape, width 5 to height 4. Add any exact typography or branding after generation.
9. Inspect the full video. Reject generic movement, synthetic materials, subject drift, weak reveal, crop loss, or any result that does not do justice to the post claim.

## Screenshot quality standard

Only use a screenshot when:
- The source page can be opened in a browser
- The screenshot is not skewed or distorted
- No words are cut halfway
- No corners or edges abruptly cut off
- The heading, byline, and main content list are clearly visible

If the source page cannot produce a clean screenshot, do NOT use a bad screenshot. Generate a mock-up via Higgsfield instead.

## Never screenshot someone else's post

Using another creator's tweet or LinkedIn post as the embedded screenshot makes the post look like a ripoff. Use their content as INSPIRATION, find/bundle real skills or resources we can claim as ours, then screenshot THOSE skills from wherever we sourced them.

## Publishing and review delivery

Every finished banner must be uploaded to a real, publicly fetchable URL before being marked ready. Verify each URL with a HEAD request and confirm `200`, `image/png`, and the expected file size. Share every option as a clearly labeled clickable Markdown link. Never deliver only a local path, `MEDIA:` attachment, or non-clickable preview. Do not schedule or publish until the user approves the final copy and media.

## Reference files

- `references/2k-centered-banner-qa.md` — Native 2K layout, centered-hook, palette-routing, GPT Image 2, proof-crop, branding, and clickable-delivery QA checklist
- `references/higgsfield-banner-generation.md` — Higgsfield CLI setup, retry pattern for transient errors, no-sudo install, `--json` output parsing, prompt design patterns
- `references/playwright-dark-screenshots.md` — Exact Playwright script template for dark-mode screenshot capture
- `references/generated-visual-invariant-qa.md` — Object counts, continuity tracing, structural rejection rules, and image-edit regeneration patterns
- `references/buffer-mcp-api.md` — Buffer MCP API correct parameter format (assets not media, channelId not channelIds, saveToDraft not status), cookie handling, verification, Python helper function
