# LinkedIn Content Engine, Full Rulebook

Everything the agent has been taught across this project's build, consolidated so it survives outside Claude's own memory system. If porting this workflow to another harness, this file plus TOOLS.md plus SKILL.md are the three documents that matter.

## The product

Daily comment-gated LinkedIn (+ X) posts. Format: viral "here's a valuable skill/workflow" post with a comment-gate CTA -> DM delivers a real lead magnet -> DM plugs MagicFit + 100 free credits. Target: D2C/ecommerce founders, agency owners, performance marketers, GTM/growth leads.

## Hard content rules

1. **Never name competitor tools in posts** (Higgsfield, Arcads, Creatify, etc.). MagicFit is the only tool ever named, and only in its natural lane (see rule 8).
2. **Four content categories**, one idea per category on the daily board:
   - **A: curated public resources.** Recently published skill files, ebooks/guides from AI labs.
   - **B: Claude/agent workflows** producing ads/UGC/statics/product-shoot creative, the MagicFit plug slot.
   - **C: marketing hacks** runnable via Claude Code or other agent harnesses, sourced from Reddit (primary), X (best for viral articles), LinkedIn, Instagram.
   - **D: skills bundle giveaways.** See the dedicated section below.
3. **Reference-first, always.** Never invent a concept cold. Scrape references with engagement filters first, mix and match, then derive hook and content.
4. **No personal-achievement content.** Never ideate from posts tied to an individual's personal creation or personal life outcome. Two banned classes: (a) a build that depends on someone else's specific tool stack we cannot swap out (MagicFit has no public API/MCP, so we can never plug it into someone else's workflow), (b) personal revenue/results claims ("$22K/day dropshipping") we have no firsthand proof of. OK to draw on: already-viral formats, opinions, community wisdom, workflows we can genuinely recreate ourselves.
5. **Two clean content lanes, never mixed in one post:**
   - Lane 1 (pure Claude/agent-harness workflow content: skills, codex, prompts) carries NO MagicFit mention and no "Claude + other tool" combos.
   - Lane 2 (non-Claude creative topics: motion ads, product shots, UGC prompts) has MagicFit as the go-to tool, no Claude involved. Prompt packs are the ideal Lane 2 asset since prompts run directly in MagicFit.
6. **Value first, saveability is the top scoring signal.** Content must be bookmarkable/saveable on its own merits. Never force a MagicFit plug into a post; if there's no natural fit, the plug lives only in the DM. Score ideas by "would the target save this", not "can we plug MagicFit".
7. **Lead magnets are multi-step, never single-pass.** Research the topic (5-10 real sources) -> define a framework -> expand each section with real depth -> compile. Thin one-shot playbooks are rejected.
8. **Trending-only.** Content must center on currently-trending, recent resources (detect via recency + engagement velocity). No outdated or basic skills, ever.
9. **Newsjack freshness bar.** A newsjack post only works if the news/source is same-day or previous-day. Anything older gets evergreen-angle framing, never "BREAKING".
- **DM offer: 100 free MagicFit credits**, framed as a reward for engaging. MagicFit signup link: https://magicfit.pushowl.com/signup?r=MAGIC3MJXK7K5J9PW. Add this to ALL DM scripts regardless of lane (not Lane 2 only anymore, updated 2026-07-13).
11. **No em dashes or en dashes anywhere, ever**, in any output (chat, docs, code, artifacts). Use commas, colons, parentheses, semicolons, or periods instead. Ranges as "40 to 80" or "40-80" (hyphen), never "40-80" (en dash). Proofread every deliverable for stray dashes before sending. This is a permanent, non-negotiable style rule for this user, applies well beyond this project.

## Banner generation strategy: 6 archetypes, mix and match (never the same twice in a row)

Reference banners analyzed: Hannah Weng (tool lockup), Nathan Hirsch (handwritten notebook), Palkush Chawla (dark skill infographic), Ruben Hassid (editorial guide), Charlie Hills (prompt box layout), Ahad Shams (workflow diagram), plus existing pipeline banners (paper-cutout product images, iMessage phone mockup, Fable 5 docs screenshot, terminal-table skills).

**6 archetypes, pick the one that best fits each post:**

1. **Tool Lockup** (Hannah Weng style): two or three brand logos joined by plus signs + big headline. Minimal, bold, dark background. Best for: partnership posts, tool integrations, "X + Y = Z" workflows.
2. **Handwritten Notebook** (Nathan Hirsch style): photo of a grid-paper notebook with handwritten prompts, pen on the page. Best for: prompt lists, cheat sheets, "save this" posts. The tactile, physical look is the most scroll-stopping because it is NOT digital. Generate via Higgsfield GPT Image 2.
3. **Dark Skill Infographic** (Palkush Chawla style): dark background, Claude branding, two-column skill list with icons, tool logos connected by dotted lines, feature boxes. Best for: skill showcases, tool comparisons, audit skills. Build as HTML composite or generate via GPT Image 2.
4. **Editorial Guide** (Ruben Hassid style): two-column, serif typography, colored boxes, calendar/deadline visuals, code blocks with actual prompts, numbered frameworks. Best for: guides, how-tos, model comparisons, cost breakdowns. Generate via GPT Image 2.
5. **Prompt Box** (Charlie Hills style): numbered sections each with a title, colored icon, and a large instruction box showing the actual prompt text. Best for: prompt guides, step-by-step instructions, "do this before X" posts. Build as HTML composite.
6. **Workflow Diagram** (Ahad Shams style): before/after layout, tool logos at top, input images on left, process in center, output images on right, dotted lines, time badges. Best for: workflow demos, tool chains, "ad factory" posts. Can be a video screenshot frame. Build as HTML composite or generate via Seedance 2.0.

**Rules for picking:**
- Never use the same archetype twice in a row.
- The format must match the content type, not a one-size-fits-all template.
- Banners contain REAL content (actual prompts, skill names, code blocks), not descriptions of content.
- Headlines are concise enough to scan, but never coded or vague. They must clearly state the audience problem, action, and payoff. Do not use contextless labels such as "Ad factory" or "10 PROMPTS" as the full hook.
- Some banners work as video frames (workflow diagrams especially). Consider a short video instead of a static image when the content is about a process/workflow.
- Brand logos always keep original colors (Claude orange #D97757, Meta blue, Google multicolor, Shopify green).
- The handwritten notebook style is the highest-engagement format because it looks human, not AI.

**Generation tools by archetype:**
- HTML/CSS composite: archetypes 3, 5, 6 (where exact text accuracy is critical)
- Higgsfield GPT Image 2: archetypes 1, 2, 4 (where a designed graphic look is better than HTML)
- Higgsfield Seedance 2.0: when the banner should be a short video instead of a static image
- Real screenshot embedded: when the post is about a specific repo, docs page, or skill file (screenshot the real thing, embed in HTML composite)
- The screenshot-proof approach is still valid and preferred when the repo/docs/skill file IS the star of the post. Mix with other archetypes across the week.

## Banner standard rules (Categories A/B/C, general)

- **All banners are dark mode.** Use a dark near-black base and route the accent palette by subject. Claude, Codex, workflow, and skills content uses Anthropic terracotta with warm ivory. Pure-ad content uses Farooq's supplied reference-image palette. MagicFit green is not a default banner palette.
- **Two banner options per approved post, every time:**
  - **Option 1, proof variant:** embed a clean, high-resolution real screenshot of the repo, skill file, docs page, resource, or lead magnet. If a source screenshot is unsuitable, build a detailed, realistic interface or workflow proof from the actual lead magnet content. The proof layer must be load-bearing, not a decorative thumbnail.
  - **Option 2, premium generated variant:** generate the core visual with Higgsfield `gpt_image_2` at native 2K. Keep all generated text and logos out of the image prompt. Composite the centered hook, original Claude logo when applicable, fact chips, CTA, Farooq's photo, and footer afterward in HTML at 2500×2000 so typography stays exact.
  Farooq picks one. Present both as clickable public links before scheduling.
- **The proof layer is mandatory and load-bearing in Option 1.** A banner that is just text cards with descriptions and no real proof is rejected. The structure is: centered headline + real screenshot or detailed proof interface + footer. Never ship a thin, text-only card grid.
- **Never screenshot someone else's post as the proof layer.** Using another creator's tweet or LinkedIn post as the embedded screenshot makes the post look like a ripoff. Instead: use their content as INSPIRATION, find/bundle real skills or resources we can claim as ours, then screenshot THOSE skills from wherever we sourced them (GitHub, docs, etc.). The embedded screenshot must always show something WE built or curated, not someone else's post.
- **Screenshot quality standard (when using the screenshot variant):** Only use a screenshot when we can open the actual landing page of the skill, repo, docs, or resource. The screenshot must be:
  - Not skewed or distorted
  - Properly positioned: showing the heading, byline/description, and the main content list
  - No words cut halfway: if the content is too tall, take a full-page screenshot and crop the ideal portion carefully, verifying no text is truncated
  - No corners or edges abruptly cut off
  - Full screen so everything important is clearly visible
  - Verified after capture: check that every word is readable, nothing is overlapping, nothing is cut at the edges
  - If the source page cannot produce a clean, properly-positioned screenshot, do NOT use a bad screenshot. Instead, generate a mock-up via Higgsfield GPT Image 2.
- **Mock-up generation via Higgsfield:** First build a detailed prompt framework specifying the core visual metaphor, realistic materials, composition, lighting, depth, negative space, and routed palette. Generate only the unbranded visual with Higgsfield `gpt_image_2` at native 2K. Add all accurate text, logos, fact chips, and footer elements afterward in HTML. The result must look like premium editorial product photography or a believable physical mockup, never a generic AI dashboard or flat illustration.
- **Layout overflow and overlap check (mandatory, every time, before sharing):** After screenshotting any HTML composite banner, verify with vision_analyze that:
  1. The proof layer (screenshot/image) does NOT overlap with the tagline text above it
  2. The proof layer does NOT overlap with the footer bar below it
  3. The caption text (if any) is fully visible and not lost between the proof layer and footer
  4. There is clear dark background space separating the tagline, proof layer, and footer
  If any overlap is found, reduce the proof layer max-height and add padding/margin until everything has breathing room. Never share a banner with overlapping elements.
- **Representative graphic generation (Option 2):** generate a premium, photorealistic, concept-specific visual with Higgsfield `gpt_image_2` at native 2K. Do not substitute FLUX unless Farooq explicitly approves the substitution. Use one dominant physical metaphor, refined materials, dimensional depth, controlled lighting, and generous negative space. No text, logos, enlarged emojis, generic dashboards, or flat infographic styling inside the generated raster.
- **All banners must have identical final dimensions: 2500×2000 pixels (5:4 landscape).** Render natively at 2K and verify exact dimensions before upload. Never upscale a 1250×1000 render.
- **Headline font size:** minimum 64px (increased 25% from the previous 50-52px standard). The headline must be the largest text element on the banner, commanding attention immediately.
- **No source URLs on banners.** Never show the GitHub URL, repo link, or any source URL on the banner. No "github.com/..." captions. The banner is a designed creative, not a citation.
- **No tagline on banners.** Skip the sub-headline/tagline entirely. The headline carries the full weight. Only the headline + visual + footer.
- **Claude branding on skill/workflow posts:** whenever the post is about skills, workflows, or automations involving Claude Code, use the Claude logo (media/claude-logo.png, terracotta starburst + black "Claude" serif text) prominently on the banner. Use Claude's color palette (terracotta/salmon-orange #D97757, black, dark background) for the overall design instead of the green accent. The Claude starburst logo should appear top-left or top-center on the banner.
- **Saved design rules that work:** dark mode, true 2500×2000 output, even spacing on every side, top-centered niche-specific hooks, dark-mode GitHub proof, and GPT Image 2 mockups designed from one strong core metaphor. Keep the footer clean with gift CTA, Farooq's photo, name, and role. Do not include MagicFit branding.
- **Headline copywriting standard (revised 2026-07-12):** headlines must sound HUMAN, not like marketing copy. They should feel like something a real person would say in conversation. Problem-solving, action-enticing, FOMO-inducing, and a value bomb for the target audience. NOT crisp/punchy ad slogans. Examples of the OLD style to avoid: "42 skills. One org chart." "Premium landing pages. $15 each." Better human style: "I found 42 skills that replace your entire marketing team." "You're paying $3,000 for something that costs $15 now." First person, conversational, problem-first. No tagline below the headline. The headline carries the full weight. No AI-like words ("unlock," "elevate," "supercharge," "game-changing," "revolutionize," "transform," "leverage," "seamless," "cutting-edge," "innovative," "empower," "harness").
- **Headlines must be specific to the niche.** Never write a headline that could apply to any topic. "Someone open-sourced everything" is too broad, it could be about anything. Spin every headline around the marketing/ad niche and the specific content: "29 agent skills. 10 for marketers. All free." not "Someone open-sourced everything." The audience (performance marketers, D2C founders, GTM leads) should know this is for them within 2 seconds of reading the headline.
- **GitHub and docs screenshots must be captured in dark mode.** Always set the browser color scheme to dark before capturing. In Playwright, use `colorScheme: 'dark'` in the browser context. Light-mode screenshots look inconsistent next to dark banners.
- **Mock-up design philosophy (Higgsfield GPT Image 2):** Mock-ups must be over-the-top and scroll-stopping, but minimal in execution. Not cluttered, not busy. One dominant visual element that hits you instantly. Pointy, punchy, creative. Design from the CORE CONCEPT of the content, not from a template. Ask: what is the single most powerful visual metaphor for this content? Then build that into one ultra-realistic image. The idea is to stop the scroll. Avoid generic dashboards, generic terminals, generic infographics. Instead: a cracking phone, a melting ad, a burning candle shaped like a creative, an hourglass with ads draining, a billboard peeling off a wall. Be creative. Be specific. Be ultra-realistic.
- **No-overlap rule:** text, images, accent shapes, callouts, connectors, logos, and footer elements must use non-intersecting bounding boxes unless a photographic crop is deliberately contained outside the text safe zone. Verify the final render, not only the HTML. Nothing decorative may cross or touch headline glyphs.
- **Headline-to-hero spacing:** leave 2.5x to 3x the normal body line-height between the bottom of the heading block and the top of the image, screenshot, or proof block. Treat that gap as protected negative space.
- **Minimal background rule:** remove unnecessary dots, fake UI pills, lines, grids, labels, connector paths, and floating cards. Use one dominant visual and at most one purposeful accent device. Create edge and impact through scale, crop, contrast, lighting, color, and an unexpected real-world metaphor, never through clutter.
- **Studio-design standard:** banners should look art-directed by a professional studio: decisive hierarchy, exact alignment, generous negative space, controlled typography, one focal point, and clean finishing. "Over the top" means brave concept and execution, not more elements.
- **Ultra-realism standard:** image variants must use recognizable real-world environments, believable materials, gravity, scale, wear, reflections, shadows, lens behavior, depth of field, and lighting. Reject glossy synthetic surfaces, ornamental circuitry, impossible floating objects, over-smoothed texture, and visually complex AI-slop compositions.
- **Before/after standard:** keep the before simple, functional, and instantly readable. The after must visibly prove the stated claim and be mind-boggling enough to stop the scroll, not merely be prettier. Build the after through a multi-step workflow: define the exact claim; choose a physical or visual proof mechanism; describe the transformed state; anchor materials and scale in the real world; specify composition, lens, lighting, and motion; add exclusions; generate multiple candidates; reject anything that does not make the claim self-evident. If the claim cannot be proven visually, do not use a before/after layout.
- **Three-variation asset system:** whenever the concept benefits from both still and motion, produce (1) a functional screenshot/evidence composite, (2) an ultra-realistic image composite, and (3) a concept-specific video. Read the post, lead magnet, and source resource first, then borrow and adapt any relevant prompts, skills, visual metaphors, or workflows. If video would be decorative rather than useful, omit it and state why.

- **Aspect: 5:4 landscape**, 2500×2000 pixels. Category D follows the same 5:4 rule. Final video assets are also 5:4 landscape, width 5 to height 4. If the generator does not support 5:4, generate in the nearest ratio with crop-safe composition, then deliberately crop and verify the final at 5:4.
- **Palette routing:** use near-black, warm ivory, and Claude/Anthropic terracotta (#D97757 family) for Claude Code, Codex, AI workflow, workflow, and skills content. For pure-ad creative content with no Claude, Codex, workflow, or skills connection, use Farooq's supplied reference-image palette. Never default back to MagicFit green.
- **Brand names always use their ORIGINAL logo and colors**, never recolored to match our palette (e.g. Claude's coral starburst, OpenAI's mark).
- **Headline: punchy, scroll-stopping, contrarian, borderline controversial.** Minimal secondary text, only what earns its place.
- **No eyebrow pills/tags with no value. No memes. No enlarged centerpiece emojis.** 1-2 small, functional emoji max (or none).
- **Text side margins:** roughly 12-15% safe margin left/right (2.5x whatever a generator's default gap looks like).
- **Source/tweet screenshots need generous inner padding**, about 1.5 letter-widths on all four edges, padded with the screenshot's own background color in the composite, not cropped tight.
- **Footer identity, every banner:** Farooq's photo (`media/farooq.png`, 600x600), name "Farooq", and title "AI Generalist | Marketing Engineer". No MagicFit logo or MagicFit footer branding.
- **MagicFit logo is prohibited on every banner** unless Farooq explicitly reverses this rule.
- **Layout overflow check, every single banner, no exceptions:** composite HTML pages use a fixed body size with `overflow:hidden`. If stacked blocks (headline + image + list + footer) exceed the frame height, the footer/CTA silently clips off-screen with NO error. Before finalizing: sum the approximate height of every stacked block against the fixed frame, and always view the final render at full size to visually confirm nothing is cut off.

## Category D: skills bundle giveaways (own rules, settled 2026-07-10)

Reference: Manzar Khokhar's "10 must-have marketing skills for Sonnet 5" LinkedIn post (Jul 8, saved at `references/manzar_skills_post.json` + `manzar_skills_banner.jpg`).

- **Definition:** a bundle of 8-12 valuable, RECENT, real skills (Claude or general agent skills) solving ONE workflow for ONE ICP (performance marketers, GTM leads, growth marketers, founders, adjacent).
- **Method 1 (skills-first, default ~80% of the time):** discover REAL existing skills, primarily on GitHub (directory repos: sickn33/agentic-awesome-skills, hesreallyhim/awesome-claude-code, coreyhaines31/marketingskills, nowork-studio/NotFair, MengTo/Skills; plus fresh-repo searches by pushed-date/star-velocity). Reddit and X are for trend signal and same-week skill-drop announcements. LinkedIn is trend signal ONLY, its skill links are DM-gated so never a source of truth. MUST have real, resolving links; never invent or claim a skill we don't have. Verify each: read the actual SKILL.md for substance, confirm the repo was pushed within roughly 30-60 days (or is new with strong star velocity), confirm the link resolves. Curate with full attribution to each creator.
- **Method 2 (idea-first, for when a bundle doesn't exist yet):** pick the idea from trend volume + ICP match + engagement signal, present 3 sub-options (4a/4b/4c) for approval, THEN build multi-step: strategy -> framework -> deep research -> mix and match found components -> create. Creation is allowed here because it is planned and detailed, never a single shot.
- **Recency is a hard bar.** No outdated or basic skills; the bundle must feel current.
- **Asset standard:** use the three-variation system when motion adds proof. Variation 1 uses a clean dark-mode repo or workflow proof. Variation 2 uses a premium ultra-realistic metaphor that visibly represents the skills working as one loop. Variation 3 is a storyboarded 5:4 video demonstrating the loop only when motion materially improves understanding. Use the original Claude logo, Anthropic terracotta palette, centered top headline, and a clean trigger-word footer. Do not add decorative fact chips unless they are necessary evidence.
- **Naming standard:** always call the bundle "skills", never "stack"/"toolkit"/"pack", in the post title, banner headline, lead magnet title, and trigger word (e.g. trigger = SKILLS).
- **Hook copy standard:** make the audience, problem, and outcome obvious in one centered headline. A flat "N skills for [ICP]" label is not enough. Use clear, human, action-oriented value language such as "Start With These 10 Claude Skills to Build Your D2C Growth Loop." Emojis are optional and should be omitted unless they add real meaning.
- **Claude logo asset:** use the real Claude logo PNG (`media/claude-logo.png`, to be supplied) in composites once available, not a text-glyph approximation.

## Video rules

- **Generate video when it adds proof:** if motion can materially demonstrate the post idea, include a video as the third variation. Do not ask by default. Omit video only when it would be decorative, generic, or unable to represent the claim honestly.
- **Multi-step strategy before every generation:** read the post, lead magnet, and source resource; state the exact claim the video must prove; identify any reusable prompt or skill; choose one visual metaphor; choose ad-style or cinematic register; define the opening keyframe, proof beat, escalation, reveal, closing hold, camera plan, physical behavior, audio/SFX, and negative prompt.
- **Storyboard framework:** use 3-5 deliberate shots and at least 8 seconds when the concept supports narrative progression. For each shot specify subject/action, camera angle and movement, duration, transition, audio cue, and what new proof the shot adds. A volume claim still needs an honest visual system, such as a rapid but readable sequence or contact-sheet reveal, not one sample pretending to represent hundreds.
- **Start-frame workflow:** art-direct or generate a strong crop-safe start image first. It must stop the scroll in the first second. Use that image to anchor the video generation so materials, subject, and composition remain controlled.
- **Final format:** deliver 5:4 landscape, width 5 to height 4. Generate in a supported landscape ratio, keep all critical action inside a 5:4 crop-safe zone, then crop and inspect the final video at 5:4.
- **No generated typography:** do not ask the video model to render exact copy. Add titles, labels, CTA, and branding during final composition.
- **QA gate:** reject and regenerate if the motion is generic, the reveal does not prove the claim, physics or materials look synthetic, the subject drifts, the crop loses key action, or the result feels like AI slop.

## Publishing/asset rules

- **Never hand over a local file path as "the asset".** Whoever reviews may not be on this machine. Every banner/video must be published to a real, fetchable public URL before being marked ready.
- **Multi-modal lead magnets must state the split in the post copy.** If a pack produces both stills and motion/video depending on section, say so explicitly ("9 for stills, 9 for motion"); don't leave the reader guessing the modality.
- **Asset hosting for any external tool (Buffer, etc.):** prefer MagicFit's own presigned-upload API over any third-party CDN or ad-hoc browser upload. See TOOLS.md for the exact call shape.

## Review asset delivery

- **Whenever banners, images, videos, or lead magnets are shared for review, include a clickable public URL for every item.** Never send only a local path, `MEDIA:` attachment, or non-clickable preview.
- When a CDN URL is available, use it as the primary review link and label every option clearly.
- **Banner review files must be true 2K output: 2500×2000 pixels for the 5:4 LinkedIn format.** Never upscale a low-resolution raster; render the full composition natively at 2K and verify pixel dimensions before delivery.
- **Banner hooks/headlines must be centered at the top center.** Do not left-align them.
- **Hooks must be immediately clear about the problem solved and the value delivered.** Avoid coded, vague, or context-dependent wording. Write action-enticing, problem-solving, high-value hooks that make the asset's purpose obvious at a glance.
- **Never use the MagicFit logo on any banner unless Farooq explicitly reverses this rule.** MagicFit branding was not part of the standing banner instructions.
- **Mockups must feel premium and realistic:** superior aesthetics, dimensional depth, refined lighting, realistic materials, detailed interfaces, intentional spacing, and polished proof elements. Flat or under-detailed placeholder mockups are not acceptable.
- **Palette routing:** use the Claude/Anthropic terracotta palette for Claude Code, Codex, AI workflow, workflow, and skills-based content. For content that is only about ads and is not connected to Claude, Codex, AI workflows, or skills, use Farooq's Brevo-style reference palette from `/Users/farooq.chisty/Downloads/WhatsApp Image 2026-07-14 at 2.55.05 PM.jpeg`. Exact sampled colors: warm pale cream `#F2F8EA` as the dominant field, forest green `#06613D`, deep green `#0D4C32`, soft mint `#E7F2E4`, supporting sage `#8EAF9B`, and white `#FBFBFB` for realistic interface cards. Use black or near-black typography, thin dark-green linework, rounded geometric fields, clean editorial negative space, and restrained soft shadows. Do not use the Brevo logo or copy its layout literally. Do not invent or substitute another palette.

## Agent delegation and execution speed

- **Use subagents whenever they can reduce turnaround time without lowering quality.** Parallelize independent work such as source discovery, topic research, lead magnet research, claim verification, and content QA. Keep dependent steps serialized, and have the main agent verify every subagent result before using it in final deliverables.
- For daily runs, launch independent Category A/B/C/D research workstreams concurrently rather than researching each category one by one.

## Human gates (non-negotiable)

- **Human gate 1 (after ideation):** In interactive mode, always present 4 ideas (one per A/B/C/D) with hook options and wait for explicit approval before building any lead magnet, copy, or media. EXCEPTION: the daily cron job (5 PM IST) builds all 4 posts autonomously without gate 1, because the user reviews the output after 5 PM and manually approves which to schedule to Buffer. Never assume which idea to build in interactive mode.
- **Human gate 2 (before publish):** Never publish or schedule to Buffer without approval of the final copy and media. The cron job does NOT push to Buffer. The user reviews the built posts after 5 PM and manually requests scheduling for the ones they approve. The only exception to gate 2 is re-scheduling or editing an already-approved post.
- **Buffer drafts on explicit request:** Farooq may explicitly request that approved posts be pushed to Buffer as drafts without scheduling or publishing. For the three-variation asset system, attach the screenshot and image variations to the main multi-image draft. Because LinkedIn cannot mix video and images in one post, create a clearly labeled video-only companion draft only when Farooq requests the video variation in Buffer. Draft creation does not authorize scheduling or publication.

## Voice and structure (STYLE_DNA summary; full detail in references/STYLE_DNA.md)

- 200-280 words, a 9-part structure: hook -> the old painful way -> the turn ("so I built/found X") -> a numbered/arrowed inventory list with concrete specifics -> "how it works" in 3-4 steps -> results -> one honest caveat line -> numbered gated CTA with a unique caps trigger word -> "P.S. repost" line.
- Hook types to rotate: I-built, credibility-number, borrowed-authority, bold-claim, out-of-the-loop, curation-authority (Cat D).
- No invented numbers or claims, ever. If we don't have a real figure, don't state one.
- First-comment text repeats the trigger word and asks people to make sure they're connected. DM script: asset link(s) + one crisp MagicFit line + the 100-free-credits offer and signup link. Include this DM script for every post, regardless of lane.

## Why any of this works

The engagement-farm genre works specifically because the gifted asset is genuinely valuable and the post reads as native content, not an ad. Naming a competitor in the post body gifts them free distribution on our own reach; keeping every rule above intact is what keeps the asset (and the account) trustworthy enough to keep converting.
