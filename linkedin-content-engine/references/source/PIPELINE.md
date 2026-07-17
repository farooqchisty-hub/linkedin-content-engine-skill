# LinkedIn Content Engine, Daily Pipeline (v3, 2026-07-10, reconciled with RULES.md and TOOLS.md)

Config in `config.json`, dedupe in `seen.json`. All hard rules live in `RULES.md`, all tool call shapes live in `TOOLS.md`, read both before running this. This file is only the sequence of steps.

## Scheduled execution architecture
The daily automation is checkpointed. Never collapse it back into one monolithic cron run.

1. 15:30 IST: discovery selects A, B, C, and D and writes `runs/YYYY-MM-DD/manifest.json`.
2. 16:00 IST: Category A and B production jobs run independently.
3. 16:30 IST: Category C and D production jobs run independently.
4. Each production job uses `runs/YYYY-MM-DD/category_X.json`, verifies every external side effect before skipping it, and never updates `seen.json`.
5. 17:30 IST: the deterministic finalizer verifies four drafts, four Notion rows, four lead magnets, eight public media URLs, zero Buffer IDs, and all required DM scripts. Only after every check passes may it atomically finalize the four `seen.json` entries and deliver the review links.
6. Internal stage success is silent. A stage reports only an exact blocker. The finalizer exits nonzero and alerts on any missing requirement.
7. The `linkedin` Hermes profile gateway must remain installed and running. All agent stages stay pinned to provider `openai-codex` and model `gpt-5.6-sol`.

## Content categories (every idea belongs to exactly one; full detail in RULES.md)
- **A. Curated public resources.** Recently published skill files, ebooks/guides from AI labs, viral GitHub repos. Package with attribution, add a quick-start layer.
- **B. Claude + ads workflows.** Claude/Claude Code workflows producing ads, UGC video, statics, product shoots. This is the MagicFit render-step slot.
- **C. Marketing hacks.** Product/ads/SEO/UGC hacks runnable via Claude Code or other agent harnesses, found on Reddit (primary), X (best for viral articles), LinkedIn, Instagram.
- **D. Skills bundle giveaways.** A curated bundle of 8-12 real, recent, linkable skills solving one workflow for one ICP. See RULES.md for the two build methods and the banner/naming standard.

## Stage 1: Discover (freshness-filtered at the query level, not after)
1. **LinkedIn:** Apify `harvestapi/linkedin-post-search`. Keep posts with >=150 comments or comment-gate signals, <=7 days old.
2. **Reddit:** Firecrawl does NOT work on reddit.com, and neither does a direct fetch with any user agent. Use the two-step Apify method in TOOLS.md (`trudax/reddit-scraper-lite` for discovery titles, `harshmaur/reddit-scraper` to verify upvotes on the shortlist). Keep >=200 upvotes or >=50 comments.
3. **X:** Apify `delicious_zebu/ultimate-x-twitter-advanced-search-scraper`, with `since:YYYY-MM-DD` built into the query string itself (see TOOLS.md), not filtered after the fact.
4. **GitHub:** trending repos and skill directories, sorted by pushed-date and star velocity, not total stars. Primary source for Category D.
5. **HN:** Algolia API with a `numericFilters=created_at_i>` cutoff in the request.
6. **AI lab drops:** check Anthropic/OpenAI/Google blogs and news search for fresh guides.
7. Dedupe every candidate against `seen.json` before it reaches the board.

## Stage 2: Ideate (reference-first)
- Build strictly from what was actually scraped; every idea cites its real source(s).
- Present FOUR ideas, one per category (A/B/C/D), each with 2-3 hook options.
- Score by: 0.45 saveability/bookmarkability (top signal), 0.35 engagement-pattern match, 0.2 giftability. Never score by "can we plug MagicFit"; the MagicFit fit only matters for deciding whether a post belongs in Lane 1 or Lane 2 (see RULES.md).

## Stage 3: Human gate 1
- Interactive mode: Wait for approval of one idea + hook before building anything. Do not proceed on assumption.
- Cron mode (daily 5 PM IST): Skip this gate. Build all 4 posts autonomously. The user reviews the output after 5 PM and manually requests Buffer scheduling for the ones they approve.

## Stage 4: Build the lead magnet (multi-step, never single-pass)
1. Research: 5-10 real sources on the topic.
2. Framework: define the skeleton and what each section needs.
3. Expansion: write each section with real depth, examples, exact prompts, thresholds, one section at a time.
4. Compile: assemble the final asset, verify every claim is sourced, strip em dashes, no competitor names, no invented numbers.
Target: something the reader would pay for. A thin one-pass playbook gets rejected before it ships.

## Stage 5: Copy + media
- Post copy per `references/STYLE_DNA.md` (9-part structure, 200-280 words) plus every rule in `RULES.md`.
- **Media, all categories:** build two native 2500×2000 options following `RULES.md`: Option 1 is a load-bearing proof variant, and Option 2 is a premium generated visual composited with exact HTML typography. Route Claude, Codex, workflow, and skills content to the terracotta palette. Route pure-ad content to the saved Brevo-style cream and forest-green palette. Never default to MagicFit green and never use the MagicFit logo.
- **Before generating any video:** ask which format fits (single video vs. static collage), per RULES.md's video rules. If a video is approved, build the full storyboard first; never a one-shot prompt.
- Every asset gets published to a real public URL (Artifact viewer page, or MagicFit's presigned-upload API per TOOLS.md) before it's marked ready. A local file path is not a deliverable.

## Stage 6: Stage + human gate 2
- Stage the lead magnet in Notion and add the post to the Notion database named "Content Engine | Hermes". Do not create, edit, schedule, or publish anything in Buffer during the build run. Farooq reviews the completed Notion entries and public asset links, then manually requests any Buffer action.
- Add a DM Script to the Notion Content Engine database entry for every post. Format: "Hey [name], here's the [title] you asked for: [lead magnet URL]. Also giving away 100 free MagicFit credits to scale your ad creatives. Claim here: https://magicfit.pushowl.com/signup?r=MAGIC3MJXK7K5J9PW" - this goes in ALL posts regardless of lane.
- Wait for explicit approval before any later Buffer action. If a first comment is needed when an approved post is eventually created in Buffer, set it via Buffer's `metadata.linkedin.firstComment` field.
- DM script for commenters: asset link(s) plus the 100-free-credits MagicFit offer with signup link: https://magicfit.pushowl.com/signup?r=MAGIC3MJXK7K5J9PW. This applies to ALL posts regardless of lane.

## Weekly
- Scrape the account's own published posts (Apify `apimaestro/linkedin-post-detail`) for real engagement numbers, and feed what worked back into `config.json`'s search queries and the hook types used.
