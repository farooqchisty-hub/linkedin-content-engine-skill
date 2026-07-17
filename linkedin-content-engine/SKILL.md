---
name: linkedin-content-engine
description: Run, recover, audit, or automate Farooq's complete LinkedIn content engine: fresh discovery, four category-specific posts and lead magnets, two native 2500x2000 media options, Notion review records, public CDN delivery, Human Gate 2, and optional Buffer drafting or scheduling. Use for daily LinkedIn pipeline work, checkpoint recovery, banner production, Notion/Buffer synchronization, and Codex or other agent-harness automation. Do not trigger for unrelated social posts or one-off generic copywriting.
version: 1.0.0
---

# LinkedIn Content Engine

Operate the full content engine from discovery through verified review delivery. Treat this skill and its references as the workflow contract. Do not claim completion from intent, local files, or a scheduler status alone.

## 1. Resolve the environment

1. Set `PROJECT_ROOT` to the working directory containing all of:
   - `RULES.md`
   - `TOOLS.md`
   - `PIPELINE.md`
   - `config.json`
   - `seen.json`
   - `references/STYLE_DNA.md`
2. Set `SKILL_ROOT` to the directory containing this `SKILL.md`.
3. Use `Asia/Kolkata` for run dates and scheduling unless the user explicitly overrides it.
4. Read project files in this exact order before acting:
   1. `RULES.md`
   2. `TOOLS.md`
   3. `PIPELINE.md`
   4. `config.json`
   5. `seen.json`
   6. `references/STYLE_DNA.md`
5. When the project copies are unavailable, use the snapshots in `references/source/` in the same order. Prefer current project files when they differ.
6. Read these workflow references before a full run or recovery:
   - `references/pipeline/checkpointed-cron-architecture.md`
   - `references/pipeline/execution-orchestration.md`
   - `references/pipeline/run-state-recovery.md`
   - `references/WORKFLOW.md`

## 2. Credential handling

Required integrations and environment variables:

| Integration | Environment variable | Legacy local file |
|---|---|---|
| Apify | `APIFY_API_TOKEN` | `~/.apify_key` |
| Firecrawl | `FIRECRAWL_API_KEY` | `~/.firecrawl_key` |
| Buffer MCP | `BUFFER_API_KEY` | `~/.buffer_key` |
| MagicFit CDN | `MAGICFIT_API_KEY` | `~/.magicfit_key` |
| Notion | `NOTION_API_KEY` | Hermes profile `.env` |
| Higgsfield | local CLI login | `~/.config/higgsfield/` |
| Codex | local ChatGPT/OAuth login | `~/.codex/auth.json` |

The private portable bundle includes `.env.private` with the current five API keys and identifiers. It is outside the skill folder on purpose.

Rules:

- Load credentials into the process environment. Never paste values into `SKILL.md`, prompts, logs, manifests, Notion, or chat.
- Never print, summarize, diff, upload, or publicly share `.env.private`, Codex OAuth material, or the Higgsfield login directory.
- Never add private credential files to a public skill ZIP or Git repository.
- Prefer environment variables. Legacy key files remain a compatibility fallback for existing project commands.
- Build authorization headers with string concatenation, not interpolated strings, when the host has a redaction filter.
- If a required credential is missing, name only the variable or file. Do not expose neighboring values.

Run the packaged preflight before first use:

```bash
python3 "$SKILL_ROOT/scripts/preflight.py" \
  --project "$PROJECT_ROOT" \
  --secrets "${LINKEDIN_ENGINE_ENV:-$PROJECT_ROOT/portable-linkedin-content-engine/.env.private}"
```

## 3. Modes

Choose one mode explicitly.

### Scheduled autonomous mode

- Stage 1 selects exactly one idea for each category using the configured weighted score.
- No Human Gate 1 pause.
- Stage 2 builds categories A, B, C, and D from the frozen manifest.
- The deterministic finalizer updates `seen.json` only after every category passes.
- Stop before Buffer. Human Gate 2 always remains mandatory.

### Interactive editorial mode

- Discovery may produce a shortlist.
- Present evidence, freshness, score, hook, trigger, lead-magnet brief, and visual concepts.
- Wait for the user's Category A/B/C/D choices at Human Gate 1.
- Freeze the approved packet in `runs/YYYY-MM-DD/manifest.json` before production.
- Continue through Notion and public review links, then stop at Human Gate 2.

### Recovery mode

- Reconcile scheduler state, running processes, current checkpoints, local drafts, Notion, public CDN URLs, `seen.json`, and Buffer.
- Classify the run as failed before work, partial production, partial handoff, awaiting Gate 2, or complete.
- Resume from the first unverified checkpoint. Do not restart valid completed work.

### Gate 2 publishing mode

- Use only after the user explicitly approves actual post copy and actual public media URLs.
- Create or update Buffer drafts by default.
- Schedule or publish only when the user explicitly provides that instruction and timing.
- Read every Buffer object back and verify text, assets, status, first comment, and time.

## 4. Checkpointed architecture

### Stage 1: discovery and selection

Write atomically:

- `runs/YYYY-MM-DD/discovery.json`
- `runs/YYYY-MM-DD/manifest.json`

Requirements:

- Discover current sources using query-level freshness filters from `TOOLS.md`.
- Use Apify for primary platform collection and Firecrawl or browser retrieval for source detail.
- Deduplicate against `seen.json` before selection.
- Select exactly one idea for Category A, B, C, and D.
- Each category record must contain 5 to 10 real source URLs, evidence, title, trigger, lane, hook, score breakdown, lead-magnet brief, proof-screenshot source, and generated-visual concept.
- Do not create drafts, lead magnets, media, Notion records, Buffer objects, or `seen.json` entries in Stage 1.
- If a complete current-date manifest exists, validate and reuse it.

Category lanes:

- **A:** curated current resources, skill files, lab guides, or spiking repositories.
- **B:** Claude or AI workflows that produce ads, UGC, static creative, or product shoots.
- **C:** runnable marketing hacks from current Reddit, X, LinkedIn, Instagram, or primary-source discussion.
- **D:** curated bundle of 8 to 12 real, current, linkable skills solving one workflow for one ICP.

### Stage 2: category production

Run one isolated stage per category. Each category owns only:

- `runs/YYYY-MM-DD/category_X.json`
- its dated draft
- its lead magnet
- its media source and final files
- exactly one matching Notion row and lead-magnet page

Input resolution order:

1. Use the current-date manifest category record when present.
2. Otherwise query for both an existing current-date draft and matching Notion row.
3. If both exist, treat them as the resumable input.
4. If only one exists, report the mismatch and do not create a duplicate.
5. If neither exists, fail with exact missing paths and identifiers.

For each category:

1. Verify 5 to 10 primary sources and claims.
2. Build or verify a deep, useful lead magnet. Do not create a shallow listicle.
3. Write or verify:
   - 200 to 280 word LinkedIn post
   - three hook options when still in editorial mode
   - first comment
   - DM delivery script
   - X version
4. Produce exactly two native 2500x2000 final images:
   - **Media 1:** load-bearing proof screenshot composite.
   - **Media 2:** premium ultra-realistic GPT Image 2 visual with exact HTML typography composited afterward.
5. Run visual QA on source and final composite.
6. Upload both final images to the MagicFit CDN.
7. Verify both public URLs return HTTP 200, `image/png`, and expected content length.
8. Create or update exactly one current-date Notion row and one lead-magnet page.
9. Read the Notion row and full paginated page back.
10. Mark `category_X.json` complete only after draft, lead magnet, both 2500x2000 files, both public URLs, required Notion properties, DM script, first comment, and zero Buffer IDs are verified.
11. Never touch Buffer or `seen.json` in a category stage.

Before every side effect, read the category checkpoint and query the destination. Store returned page IDs and public URLs immediately and atomically.

## 5. Copy and claim rules

Apply current `RULES.md` and `STYLE_DNA.md`. At minimum:

- Use real evidence. Never invent spend, revenue, ROAS, adoption, timing, or performance claims.
- Exclude competitor tool names from post copy where the project rules ban them.
- Use short paragraphs and human language.
- Never use em dashes or en dashes in copy or banner text.
- Avoid AI filler such as unlock, elevate, supercharge, game-changing, revolutionize, transform, leverage, seamless, cutting-edge, innovative, empower, and harness.
- Use one countable, genuinely useful gated asset.
- Keep the CTA and trigger word consistent across post, first comment, DM, lead magnet, Notion, and Buffer.
- Do not reuse a source already recorded in `seen.json`.

## 6. Media contract

Read `references/banner/2k-centered-banner-qa.md` and `references/vendor/social-media-banners/SOCIAL_MEDIA_BANNERS_GUIDE.md` before rendering.

Non-negotiables:

- Final size is exactly 2500x2000, 5:4 landscape.
- Dark studio-clean minimalism with one focal point.
- Top-centered headline around 120 to 132 px at native size.
- Keep 2.5x to 3x normal line-height as empty space between headline and proof or hero.
- No overlaps, clipping, decorative filler, source URL, tagline, fake UI, or fake evidence.
- No MagicFit logo or MagicFit green unless the user explicitly reverses that rule.
- For Claude, skills, agents, or workflow content, use original Claude branding and terracotta `#D97757` with warm ivory and near-black.
- Add exact text and real logos in HTML after image generation.
- Use bundled brand assets from `assets/brand/` when current project assets are unavailable.
- Generate Media 2 with Higgsfield GPT Image 2 at 2K. Use `references/vendor/higgsfield-generate/HIGGSFIELD_GENERATE_GUIDE.md` when command details are needed.
- Define measurable visual invariants before generation. Reject incorrect counts, broken continuity, impossible physics, fake text, or distorted geometry.
- Inspect the actual pixels at full size before upload.
- Deliver each option as a clearly labeled clickable public URL, never only a local path.

Render HTML with:

```bash
node "$SKILL_ROOT/scripts/render_html.js" INPUT.html OUTPUT.png 2500 2000
```

The bundled renderer assumes Google Chrome at the standard macOS application path. Adapt the executable path on another OS.

## 7. Notion contract

Read `references/pipeline/notion-integration.md`.

- Discover the live database schema before writes. Do not assume title or media property names.
- Use Notion API version `2025-09-03` for page operations unless an endpoint requires a documented older version.
- Search by exact run date, category, and title before creating anything.
- Paginate block reads until `has_more` is false.
- Compare semantic block content after writes.
- Use public `pushowl.notion.site` URLs for lead magnets and DM delivery when available.
- The API cannot enable Share to web. If a new public page requires that UI-only toggle, report the exact page and block final completion until public HTTP verification passes.
- Empty Buffer properties are valid only when semantically empty, not merely present as arrays.

## 8. Buffer contract and Human Gate 2

Read `references/pipeline/buffer-mcp.md` and `references/banner/buffer-mcp-api.md`.

- Endpoint: `https://mcp.buffer.com/mcp` using MCP JSON-RPC over HTTP.
- Initialize with a cookie jar and use it for every subsequent call.
- Accept both `application/json` and `text/event-stream`.
- Treat MCP errors embedded in HTTP 200 responses as failures.
- Use `channelId`, `assets`, `schedulingType`, and `saveToDraft` according to the live schema.
- Default Gate 2 action is `saveToDraft: true`.
- Read every post back. Draft acceptance requires `status == "draft"`, `dueAt` empty, `sentAt` empty, current text, expected assets, and current first comment.
- Never infer Gate 2 approval from a prior run, scheduler configuration, or generic request to run the content pipeline.

## 9. Deterministic finalizer

The finalizer, not an agent's prose, decides whether the daily batch is complete.

Run from the project root:

```bash
bash "$SKILL_ROOT/scripts/finalize_daily_run.sh"
```

When using the project copy instead:

```bash
bash scripts/finalize_daily_run.sh
```

The finalizer must:

- require exactly four categories
- verify unique and complete Notion records
- verify drafts, lead magnets, DM scripts, and first comments
- verify two public media URLs per category
- verify every final PNG is exactly 2500x2000
- require no Buffer IDs before Gate 2
- update `seen.json` once and atomically only after all checks pass
- exit nonzero with exact failures when any invariant is missing
- output clearly labeled public review links only on success

Do not convert an audit failure into success. Resume the named category from its first incomplete checkpoint and rerun the audit.

## 10. Harness orchestration

### Codex CLI

Codex discovers repository skills at `.agents/skills`. Install this skill with the bundle installer or copy the `linkedin-content-engine` folder there.

Interactive use:

```text
Use the linkedin-content-engine skill. Run today's scheduled autonomous pipeline through verified Notion review delivery. Stop before Buffer.
```

Non-interactive use:

```bash
python3 portable-linkedin-content-engine/skill/linkedin-content-engine/scripts/run_codex_daily.py \
  --project "$PWD" \
  --secrets "$PWD/portable-linkedin-content-engine/.env.private"
```

The orchestrator invokes separate `codex exec` sessions for Stage 1 and each category, runs independent categories with bounded concurrency, then executes the deterministic finalizer. It passes `--ask-for-approval never`, enables live search, and uses the requested local sandbox mode. Use only on a trusted machine.

### Other agent harnesses

- Mount or copy this directory as an Agent Skill compatible with the open Agent Skills standard.
- Explicitly instruct the agent to use `linkedin-content-engine`.
- Give it a shell, file read/write, web search, browser, image inspection, and ability to run local commands.
- Inject the five API keys as environment variables. Keep them outside prompt text.
- Run Stage 1, Stage 2A/B/C/D, and final audit as separate fresh sessions when the harness context window is limited.
- Parallelize category work only when each worker owns a separate category checkpoint.
- Serialize shared job-store mutations and all `seen.json` or Buffer writes.
- Require verifiable handles from workers and read them back in the parent.

See `references/HARNESS_ADAPTERS.md` for installation, scheduling, and prompt patterns.

## 11. Recovery and acceptance

Call the flow working only when all of these are proven:

- the intended scheduler or orchestration process actually fired
- every stage has a fresh terminal result
- category checkpoints agree with local and remote state
- the finalizer exits zero
- all public review URLs are fetchable
- `seen.json` contains the finalized four items exactly once
- Buffer is untouched before Gate 2
- after Gate 2, Buffer readback matches the approved state
- delivery reaches the intended destination without a delivery error

When asked whether the flow works, state the highest verified checkpoint and exact missing invariant. Never answer yes because job definitions merely exist.

## 12. References

Start with:

- `references/WORKFLOW.md`
- `references/HARNESS_ADAPTERS.md`
- `references/SECURITY_AND_SECRETS.md`
- `references/source/RULES.md`
- `references/source/TOOLS.md`
- `references/source/PIPELINE.md`
- `references/source/config.json`
- `references/source/STYLE_DNA.md`
- `references/pipeline/checkpointed-cron-architecture.md`
- `references/pipeline/run-state-recovery.md`
- `references/pipeline/cron-runtime-verification.md`
- `references/pipeline/notion-integration.md`
- `references/pipeline/magicfit-cdn.md`
- `references/pipeline/buffer-mcp.md`
- `references/vendor/social-media-banners/SOCIAL_MEDIA_BANNERS_GUIDE.md`
- `references/vendor/higgsfield-generate/HIGGSFIELD_GENERATE_GUIDE.md`
