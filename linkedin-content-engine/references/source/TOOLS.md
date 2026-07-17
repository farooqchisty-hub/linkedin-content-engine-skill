# Validated Tool Cheatsheet (compiled from real failures, 2026-07-10)

Copy these exact shapes. Every entry here cost a failed round-trip to learn; do not re-derive.

## Apify (key: ~/.apify_key, append `&timeout=280` to run-sync URLs)

**LinkedIn post search** `harvestapi~linkedin-post-search`
`{"searchQueries":["..."],"sortBy":"date","maxPosts":12}`
Engagement lives at `item.engagement.comments/likes/shares`; URL at `item.linkedinUrl`.

**LinkedIn post detail (own posts + references)** `apimaestro~linkedin-post-detail`
`{"post_urls":["..."]}` (array, NOT post_url). Media at `item.media[].url`.

**X search** `delicious_zebu~ultimate-x-twitter-advanced-search-scraper`
`{"searchTerms":["claude skill min_faves:300 since:2026-07-08"],"splitMode":"day","language":"en","maxTweetsPerTerm":20}`
- splitMode MUST be day|week|month.
- ALWAYS put `since:YYYY-MM-DD` in the query itself; without it you get all-time top and burn tokens post-filtering (320 items to find 20 fresh ones).
- Dates parse with `datetime.fromisoformat(t['createdAt'])`.
- DO NOT use `api-ninja~x-twitter-advanced-search` (ignores queries, returns firehose junk).

**Reddit** two-step: `trudax~reddit-scraper-lite` `{"startUrls":[{"url":"https://reddit.com/r/PPC/top/?t=week"}],"maxItems":90}` for titles (NO scores),
then `harshmaur~reddit-scraper` `{"startUrls":[{"url":"<thread>"}],"searchPosts":false,"searchComments":false,"maxItems":10}` for upVotes on the shortlist.
reddit.com blocks direct JSON (any UA) AND Firecrawl. Firecrawl also blocks linkedin.com.

## Firecrawl (key: ~/.firecrawl_key)
- USE for: general web search (firecrawl_search, e.g. researching a tool's pricing page, finding an official docs URL) and scraping general web pages/docs once you have the URL (firecrawl_scrape, e.g. pulling real text off docs.anthropic.com or platform.claude.com for a sourced lead magnet).
- DO NOT use for linkedin.com or reddit.com. Both are hard-blocked ("we do not support this site" on any URL, every time). Use Apify for those two domains instead, see above.
- Can agent-browser replace Firecrawl? Only partially, and NOT for LinkedIn/Reddit. Breakdown:
  - Known-URL page scraping (docs, general web pages): agent-browser works fine as an alternative, no domain restrictions. Use whichever is more convenient.
  - General web search (finding a URL/answer via keyword when you don't have one yet): keep Firecrawl. A browser driving Google/Bing search results is slower, breaks on layout changes, and hits CAPTCHAs/rate limits that a real search API does not.
  - LinkedIn and Reddit specifically: DO NOT use agent-browser with Farooq's logged-in session to scrape either site. This is a safety rule, not just a technical one: LinkedIn actively detects and can ban accounts for automated scraping. The whole reason this pipeline uses cookie-less Apify actors for LinkedIn is to protect the real account from that exposure. Swapping in a logged-in browser here reintroduces the exact risk Apify was chosen to avoid. Keep LinkedIn and Reddit on Apify permanently, regardless of what happens with Firecrawl elsewhere.

## Higgsfield CLI (auth: `higgsfield account status`)
- **Binary location:** `~/.local/bin/hf` (not on PATH; use full path or add to PATH)
- **Version:** 1.1.10. Account: dawnjoe054@gmail.com, Ultimate plan, 1065 credits as of 2026-07-10.
- **Image generation (default):** `~/.local/bin/hf generate create gpt_image_2 --prompt "..." --aspect-ratio 4:3 --resolution 2k --wait --wait-timeout 20m --json` (GPT Image 2 for high-fidelity general generation). The current CLI uses the global `--json` flag. `--output json` is invalid and fails with `Unknown params: output`. Keep generated text and logos out of the prompt; composite accurate typography afterward at 2500×2000.
- **Video generation (default):** `higgsfield generate create seedance_2_0 --prompt "..." --start-image ./first.png --duration 12 --resolution 4k --wait` (Seedance 2.0 for serious motion, image-to-video, 4-15s).
- **Nano Banana 2/Lite/Pro:** for character, cartoon, stylized, and reference-driven image work.
- **Marketing Studio:** for ads, UGC, product demos, unboxing, presenter videos (`marketing_studio_video`, `marketing_studio_image`).
- **Upload any local file for a public URL:** `higgsfield upload create <file> --json` returns cloudfront url.
- **Parallel image gens:** background one bash launching N `&`-forked calls writing url files; check files, not task stdout. Silent failures happen: count output files.
- **gpt_image_2 aspect enum:** 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3 (NO 5:4; gen 4:3 then sips-crop, or compose in HTML at exact px).
- **seedance_2_0 aspect enum:** auto, 16:9, 9:16, 4:3, 3:4, 1:1, 21:9 (NO 4:5). Supports --start-image, --duration 4-15, --generate-audio true.
- Skills installed at `~/.agents/skills/higgsfield-*` (generate, marketplace-cards, product-photoshoot, soul-id, websites). Load the `higgsfield-generate` skill for full model catalog and Marketing Studio workflow.

## MagicFit CDN upload (preferred hosting for Buffer assets)
1. API key in ~/.magicfit_key. Auth: `Authorization: Bearer *** (use concatenation, not f-strings).
2. `curl "https://magicfit.pushowl.com/api/upload?filename=X.png&contentType=image%2Fpng" -H "Authorization: Bearer *** returns `{signedUrl,fileUrl}`.
3. `curl -X PUT "$signedUrl" -H "Content-Type: image/png" --data-binary @file`.
4. Verify fileUrl with `curl -I` (expect 200), then use in Buffer.
API docs: magicfit.pushowl.com/api/docs (Swagger, ?format=json).

## Notion API
- Key in ~/.hermes/.env as NOTION_API_KEY. Auth: `Authorization: Bearer *** concatenation).
- Parent workspace page ID: 394ffc5cf29f819f814ecc455af90bb7
- Content Engine database ID: 399ffc5c-f29f-8137-8bb2-df8e4cbf0a9f (named "Content Engine | Hermes", child of parent page)
- Content Engine data source ID: 399ffc5c-f29f-819e-9111-000be9fed654. With Notion-Version 2025-09-03, query rows via `POST /v1/data_sources/399ffc5c-f29f-819e-9111-000be9fed654/query`; using the database ID in that endpoint returns 404.
- Current properties include: Post (title), Status, Date, Category, Lane, Hook Type, Trigger Word, Lead Magnet, Media 1, Media 2, First Comment, DM Script, Source URLs, and Buffer ID.
- Create page: POST https://api.notion.com/v1/pages with parent {page_id or database_id}, properties, and markdown content field (Notion-Version: 2025-09-03)
- Share-to-web toggle is UI-only, cannot be set via API. User must toggle manually for public links.
- Notion code blocks do not accept language `text`. When converting fenced markdown, map `text` to `plain text` before appending blocks. A batch containing `language: "text"` returns HTTP 400 validation_error.

## Buffer MCP
- **create_post tool:**
  - Required params: `channelId` (singular string, NOT `channelIds`), `schedulingType` ("automatic" or "notification")
  - Text: `text` (string)
  - Media: `assets` (NOT `media`). Format: `[{"image": {"url": "https://...", "metadata": {"altText": "description"}}}]`. The `altText` is required.
  - Save as draft: `saveToDraft: true` (NOT `status: "draft"`)
  - Do NOT pass `organizationId` to create_post (it is not a valid param and causes validation errors)
  - Example call: `mcp_call("create_post", {"channelId": li_channel, "schedulingType": "automatic", "text": post_text, "assets": [{"image": {"url": banner_url, "metadata": {"altText": "alt text"}}}], "saveToDraft": True})`
- Auth: full `Authorization: Bearer *** single curl arg. Splitting "Authorization:" and the Bearer value into separate args causes 401 "Authorization header is required".
- Cookie jar needed: `-c` on the initialize call (write cookies), `-b` on all subsequent calls (read cookies). Without cookies, subsequent calls fail with the same 401.
- Accept header MUST include both: `-H "Accept: application/json, text/event-stream"`. Without it, HTTP 406.
- Full handshake: (1) `initialize` with protocolVersion 2024-11-05, (2) `notifications/initialized` notification, (3) `tools/call` with tool name + arguments.
- 15 tools available. Key ones: `get_account` (org ID + timezone, call first), `list_channels` (needs organizationId arg), `list_posts`, `create_post`, `edit_post`, `get_post`, `delete_post`.
- **Live `list_posts` schema verified 2026-07-16:** `status` must be an array, e.g. `["draft", "scheduled"]`, never a string. Pagination is cursor-based: use `first` (1–100) and then `after: pageInfo.endCursor` while `pageInfo.hasNextPage` is true. Results are returned under `edges[].node`, not `posts` or `items`. Use `sort: [{"field":"createdAt","direction":"desc"}]` when auditing recent content.
- Account timezone: Asia/Kolkata (UTC+5:30). Always use this offset for dueAt when scheduling. Call get_account to get currentTime as the "now" reference.
- schedulingType MUST be "automatic" for linkedin + twitter ("notification" rejected).
- **Live draft schema verified 2026-07-15:** `create_post` and `edit_post` use `assets`, not `media`. Each image must be shaped as `{"image":{"url":"PUBLIC_URL","metadata":{"altText":"...","dimensions":{"width":2500,"height":2000}}}}`.
- To keep a post unscheduled, pass `saveToDraft: true`. Do NOT use `status: "draft"`; that field is not in the live schema and is ignored, causing the post to be added to the publishing queue.
- `edit_post` requires `postId`, `schedulingType`, and `mode`, and must also include the current `text` or `assets`; sending only `saveToDraft` fails with `Post must have either text or media`.
- Assets are URL-only (no byte upload). LinkedIn supports multiple image assets, but CANNOT mix video + image in one post (image silently dropped).
- LinkedIn metadata supports firstComment (schedule the gate comment automatically!).
- Org 6a4fd5a08706ff6178531e0a. LinkedIn channel 6a4fd8c140483446288a7234 (farooqchisty). X channel 6a4fd65440483446288a63a6 (farooqsheik).
- As of 2026-07-10: 2 posts already scheduled (both LinkedIn). Paper-cutout prompt pack (id 6a4fd997faf3518fe4a4ffa5, due 11:07 UTC, has 9s video). iMessage ad mockup (id 6a4fd98ba05e7137e7c72b2d, due 08:38 UTC, has image banner). 0 drafts.
- Never call introspect_schema for routine ops; everything needed is above.
- Python note: when building the auth header in code, use string concatenation (`"Authorization: " + "Bearer " + key`), NOT f-strings with the key variable, or the platform's redaction filter mangles the closing quote and breaks syntax.

## HN Algolia
`curl -sG "https://hn.algolia.com/api/v1/search" --data-urlencode "query=X" --data-urlencode "tags=story" --data-urlencode "numericFilters=created_at_i>$EPOCH"`
Use curl -G with --data-urlencode; python urllib approaches 400'd.

## GitHub API (no auth; search = 10 req/min)
Repos: `/search/repositories?q=X+pushed:%3E2026-06-09&sort=stars`. Contents: `/repos/O/R/contents/PATH`. Raw file: `raw.githubusercontent.com/O/R/main/PATH`.
Read SKILL.md via raw (not rate-limited like search). Directory repos for Cat D: sickn33/agentic-awesome-skills (CATALOG.md greppable), coreyhaines31/marketingskills (skills/), nowork-studio/NotFair, MengTo/Skills (agent-skills/), hesreallyhim/awesome-claude-code.

## agent-browser
- Element screenshot: `screenshot "<selector>" out.png` (positional, NOT --selector).
- Upload to hidden inputs: `upload "input[type=file]" /abs/path` (CSS selector; @refs on drop-zones fail).
- Exact-size banner capture: set viewport to target px FIRST, screenshot = the crop (never sips-crop after; sips cropOffset is unreliable).
- Zoom source pages before screenshotting: `eval "document.body.style.zoom='1.5'"` + remove cookie banners via eval.
- Profiles need full paths and only apply on daemon start (`close --all` first).

## Exact HTML composite rendering
- Playwright is a project dependency. If `node -e "require('playwright')"` fails, run `npm install playwright` once in the project workdir.
- Chrome executable: `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`.
- Render any final HTML at native 2500x2000 with `node scripts/render_html.js INPUT.html OUTPUT.png 2500 2000`.
- Verify the PNG dimensions and inspect the rendered pixels before upload. Never render at 1250x1000 and upscale.

## Efficiency rules (token burn)
1. NEVER print raw API responses/schemas into context; parse in python/jq and print only the fields needed.
2. Banner QA: pre-sum block heights vs frame BEFORE first render; target ONE render + ONE full-size Read. For intermediate layout checks use a half-scale viewport screenshot (625x500) to cut vision tokens.
3. Freshness filters go IN the query (since:, pushed:>, numericFilters), not in post-processing.
4. Batch Notion page creates into one create-pages call (it accepts arrays).
5. Long generations (video, multi-image) always run_in_background; never poll with sleep in foreground.
6. Reference scrapes get digested into a .md once (like references/corpus.md); never re-read raw JSON dumps.

## Hermes cron reliability
1. The `linkedin` profile gateway must be running or no scheduled job will fire. Verify with `hermes --profile linkedin gateway status` after setup or restart.
2. Pin the recurring job to provider `openai-codex` and model `gpt-5.6-sol`. Never use provider `openai` for the OAuth credential. Run a one-message smoke test against the pinned route before trusting the schedule.
3. Hermes disables cron-management tools inside cron-run sessions. A one-shot cron helper cannot pause, resume, list, or edit another cron job. Never create a self-resume helper. Any pause or resume must be performed from the parent interactive session.
4. Do not cram discovery, four lead magnets, four copies, eight banners, uploads, Notion writes, and final verification into one monolithic agent run. It has already hit the tool-call iteration cap. Use checkpointed stages with one category per production job and a final verification job.
5. Every stage writes a dated manifest immediately after each verified side effect. Later stages resume from the first unverified checkpoint and must not duplicate Notion pages, CDN uploads, `seen.json` entries, or completed category files.
6. Do not report the flow repaired until the provider smoke test passes, the profile gateway is running, a real staged test run completes, and every required side effect is read back.
