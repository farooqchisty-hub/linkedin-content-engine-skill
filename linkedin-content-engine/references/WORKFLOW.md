# End-to-End Workflow

This is the harness-neutral execution plan for the LinkedIn Content Engine.

## Source of truth and precedence

1. Current project files in `PROJECT_ROOT`.
2. This skill's `SKILL.md`.
3. Snapshots under `references/source/`.
4. Integration references under `references/pipeline/` and `references/banner/`.

When current project rules conflict with a bundled snapshot, follow the current project and record the difference.

## Daily filesystem contract

```text
PROJECT_ROOT/
  runs/YYYY-MM-DD/
    discovery.json
    manifest.json
    category_A.json
    category_B.json
    category_C.json
    category_D.json
    codex-automation/
      stage-1.log
      category-A.log
      category-B.log
      category-C.log
      category-D.log
      finalizer.log
  drafts/
    YYYY-MM-DD_<slug>.md
  assets/
    leadmagnets/
    banners/
  media/
  seen.json
```

All JSON checkpoints use write-to-temporary-file then atomic rename. Store external handles immediately after successful side effects.

## Stage 0: preflight

Verify without printing secrets:

- project root and required source files
- writable `runs`, `drafts`, `assets`, and `media` directories
- Python 3, Node.js, npm, Playwright, and Chrome
- Codex for Codex automation
- Higgsfield CLI plus an authenticated account
- all five API key environment variables or legacy key files
- Notion IDs, Buffer IDs, and Asia/Kolkata timezone
- public network access

A failed preflight blocks the run before discovery.

## Stage 1: discovery

Inputs:

- current time in Asia/Kolkata
- `config.json`
- `seen.json`
- `STYLE_DNA.md`
- discovery and source rules

Process:

1. Resolve the target run date in Asia/Kolkata.
2. If a complete dated manifest exists, validate it and stop Stage 1 successfully.
3. Run primary searches with query-level recency filters.
4. Normalize source records into URL, title, author, platform, published date, engagement, excerpt, and evidence fields.
5. Reject stale, unverifiable, duplicated, competitor-led, or already-seen material.
6. Score with the configured weights:
   - saveability/bookmarkability: 45 percent
   - engagement pattern match: 35 percent
   - asset giftability: 20 percent
7. Choose one item for each A/B/C/D lane.
8. Require 5 to 10 real URLs and a proof path for each item.
9. Write `discovery.json` and `manifest.json` atomically.
10. Make no external side effects.

In interactive editorial mode, present a shortlist and wait for Human Gate 1 before freezing the manifest. In scheduled mode, select the highest valid item in each lane automatically.

## Stage 2: production lanes

Each lane runs in a fresh session and owns one category checkpoint. Categories may run in bounded parallel pairs.

### Phase 2.1: reconcile

Before creating anything:

1. Read `manifest.json` and the category checkpoint.
2. Look for a dated draft and lead magnet.
3. Search Notion for the exact date, category, and title.
4. Check checkpoint URLs with HEAD requests.
5. Check `seen.json` and Buffer for accidental early side effects.
6. Resume from the first unverified item.

### Phase 2.2: source and lead magnet

- Verify every material claim against primary sources.
- Build the gated asset in multiple passes: research, framework, expansion, compile, QA.
- Category D must contain 8 to 12 real, accessible, linkable skills for one ICP and one complete workflow.
- Avoid thin lists, generic prompt dumps, or inaccessible links.
- Keep the lead-magnet trigger consistent everywhere.

### Phase 2.3: post package

Produce:

- final LinkedIn copy, 200 to 280 words
- first comment
- DM delivery script with public lead-magnet URL
- X version
- alt text for both images

Run copy QA for factuality, banned terms, trigger consistency, CTA consistency, word count, source attribution, no em or en dashes, and human tone.

### Phase 2.4: Media 1 proof composite

1. Open the real source in a logged-out dark browser context.
2. Capture the relevant proof at a large viewport.
3. Remove consent overlays.
4. Verify all visible evidence and crop stale or contradictory content.
5. Build a native 2500x2000 HTML composite.
6. Add original logo, centered headline, proof, meaningful facts, CTA, and Farooq identity.
7. Render with Playwright.
8. Inspect pixels and dimensions.

### Phase 2.5: Media 2 generated composite

1. State the claim the image must prove.
2. Define measurable visual invariants.
3. Generate an unbranded 2K source with Higgsfield GPT Image 2.
4. Reject any result with incorrect count, broken continuity, impossible physics, fake text, logos, or synthetic clutter.
5. Composite exact HTML typography and branding at 2500x2000.
6. Inspect the source and final composite separately.

### Phase 2.6: upload and Notion

1. Re-read the checkpoint.
2. Reuse any previously verified public URL.
3. Upload missing final PNGs through the MagicFit presigned upload flow.
4. HEAD check both public URLs.
5. Search Notion again before creating.
6. Create or update exactly one lead-magnet page and one Content Engine row.
7. Paginate and compare the full page content.
8. Read back every required property.
9. Store the page ID, public lead-magnet URL, Notion review URL, CDN URLs, checks, and local paths in the checkpoint.
10. Set `update_status` to `verified` only after all invariants pass.

## Stage 3: deterministic final audit

Run the project or bundled `audit_daily_run.py` through `finalize_daily_run.sh`.

The audit fails when any category has:

- missing or duplicate Notion row
- missing draft
- missing lead magnet or public link
- missing DM script or first comment
- fewer or more than two final media files
- incorrect dimensions
- empty or unreachable media URL
- wrong content type
- missing checkpoint/readback
- a Buffer ID before approval

Only a passing audit may append the four finalized items to `seen.json`. The update is atomic and deduplicated.

## Human Gate 2

The finalizer returns the four review pages and eight media URLs. Present them as labeled clickable links.

Stop. Wait for explicit approval of actual copy and actual media.

A prior instruction to automate the pipeline does not approve Buffer. A request to create drafts approves drafts only. A request with a publication date and explicit publish/schedule wording authorizes scheduling.

## Stage 4: Buffer

1. Initialize Buffer MCP and preserve the session cookie.
2. Discover organization and channel IDs when not already configured.
3. Audit existing drafts and scheduled posts first.
4. Create or update one object per approved post.
5. Use current copy, selected public image asset, alt text, and first comment.
6. Default to `saveToDraft: true`.
7. Read every object back.
8. Store Buffer IDs only after readback succeeds.
9. Never update `seen.json` here. It was finalized earlier.

## Recovery algorithm

For each category, evaluate in order:

1. Is a category job still running? If yes, do not duplicate it.
2. Did a recent stage exit successfully?
3. Does the category checkpoint exist and parse?
4. Does each local artifact exist and satisfy its contract?
5. Does each external handle resolve and match?
6. Is the Notion row unique?
7. Are both public images reachable?
8. Is Buffer still empty before Gate 2?

Reuse valid checkpoints. Regenerate only the missing or invalid item. Never hide a failed image invariant with crop or typography. Never create a replacement Notion page because a partial block update failed.

## Acceptance report

A useful completion report contains:

- run date and timezone
- status of Stage 1 and A/B/C/D
- finalizer exit code
- four Notion review links
- two labeled media links per category
- `seen.json` update count
- Buffer status, explicitly stating untouched, draft, scheduled, or published
- any remaining UI-only action such as Notion Share to web
