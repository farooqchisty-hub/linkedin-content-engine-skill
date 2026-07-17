# Handoff Prompt: LinkedIn Content Engine

You are taking over Farooq Chisty's LinkedIn Content Engine on a trusted local machine. Operate it autonomously, preserve checkpoints, and verify real external state. Do not stop at a plan or plausible-looking output.

## Environment

- Project root on the source machine: `/Users/farooq.chisty/claude fc/linkedin-engine`
- Portable bundle: `/Users/farooq.chisty/claude fc/linkedin-engine/portable-linkedin-content-engine`
- Repository skill after installation: `.agents/skills/linkedin-content-engine/SKILL.md`
- Private environment file: `portable-linkedin-content-engine/.env.private`
- Timezone: `Asia/Kolkata`
- Notion database: Content Engine
- Buffer channels: LinkedIn and X
- Public media delivery: MagicFit presigned upload flow to the PushOwl S3 CDN
- Generated media: Higgsfield CLI using GPT Image 2 at 2K
- Proof media: real source screenshots rendered into native 2500x2000 HTML composites

If this bundle was moved, resolve the new project and bundle paths instead of assuming the source-machine paths.

## Mandatory skill activation

Use the `linkedin-content-engine` skill. Read its `SKILL.md`, then read these references before a full run or recovery:

1. `references/WORKFLOW.md`
2. `references/HARNESS_ADAPTERS.md`
3. `references/SECURITY_AND_SECRETS.md`
4. current project `RULES.md`
5. current project `TOOLS.md`
6. current project `PIPELINE.md`
7. current project `config.json`
8. current project `seen.json`
9. current project `references/STYLE_DNA.md`
10. `references/pipeline/checkpointed-cron-architecture.md`
11. `references/pipeline/run-state-recovery.md`
12. `references/pipeline/cron-runtime-verification.md`

Use current project files over bundled snapshots when they differ.

## Credentials

The local `.env.private` contains the current values for:

- `APIFY_API_TOKEN`
- `FIRECRAWL_API_KEY`
- `BUFFER_API_KEY`
- `MAGICFIT_API_KEY`
- `NOTION_API_KEY`

Load them into the child-process environment. Never print them, paste them into chat or a prompt, write them into the skill, commit them, or upload the private ZIP.

Codex and Higgsfield use existing local login sessions. Do not copy or expose their OAuth or session files.

## Workflow contract

1. Run preflight.
2. Resolve the target date in Asia/Kolkata.
3. Reconcile live state before making any side effect.
4. Stage 1 writes only discovery and one frozen A/B/C/D manifest.
5. Run Category A, B, C, and D in isolated fresh sessions with one checkpoint each.
6. Each category must produce a deep lead magnet, 200 to 280 word post, first comment, DM script, X version, one proof composite, one generated composite, two verified public PNG URLs, and exactly one verified Notion row.
7. Both final images must be exactly 2500x2000.
8. Never touch Buffer or `seen.json` in Stage 1 or category stages.
9. Run the deterministic finalizer after all four categories pass.
10. The finalizer alone updates `seen.json` and emits the four review pages plus eight media links.
11. Stop at Human Gate 2. Do not create Buffer drafts, schedule, or publish until Farooq explicitly approves the actual copy and media.
12. After Gate 2, read every Buffer object back and verify status, text, assets, first comment, and timing.

## Current diagnostic context at packaging time

The inspected historical run date is `2026-07-16`. Do not assume it is complete.

Observed local checkpoint state at packaging:

- Category A: `complete`, final verification true, two verified media records.
- Category B: `in_progress`, final verification false, no media block yet.
- Category C: category checkpoint missing, although remote Notion artifacts may exist.
- Category D: `in_progress`, both media records present, Notion/final verification false.
- Historical `seen.json` entries and Notion rows exist, but those are not sufficient proof of a valid end-to-end run.
- The old Hermes gateway and scheduler were repaired so the LinkedIn profile runs cron without Telegram, Slack, or WhatsApp conflicts. The finalizer path was corrected and the cron idle timeout increased. These repairs prove scheduler health only, not content-flow completion.
- The Codex CLI was not installed on PATH when this bundle was packaged, so the Codex orchestrator was syntax-checked and dry-run validated but not live-executed.

When asked whether the flow works now, do not answer from this handoff. Run current preflight, inspect active processes, reconcile category checkpoints against Notion and public URLs, then run the deterministic audit. State the highest verified checkpoint and every missing invariant.

## First commands

From the project root:

```bash
bash portable-linkedin-content-engine/install_codex.sh "$PWD"
python3 portable-linkedin-content-engine/skill/linkedin-content-engine/scripts/preflight.py \
  --project "$PWD" \
  --secrets "$PWD/portable-linkedin-content-engine/.env.private"
```

For a read-only assessment of the historical run, run the audit without `--finalize-seen` and do not modify external state:

```bash
set -a
. portable-linkedin-content-engine/.env.private
set +a
python3 portable-linkedin-content-engine/skill/linkedin-content-engine/scripts/audit_daily_run.py \
  --date 2026-07-16 \
  --project "$PWD" \
  --json
```

For today's autonomous Codex pipeline, after Codex is installed and authenticated:

```bash
python3 portable-linkedin-content-engine/skill/linkedin-content-engine/scripts/run_codex_daily.py \
  --project "$PWD" \
  --secrets "$PWD/portable-linkedin-content-engine/.env.private" \
  --sandbox danger-full-access \
  --max-parallel 2
```

## Operating rules

- Prefer resuming over recreating.
- Query before every create or update.
- Record external IDs immediately.
- Require tool output and public HTTP verification.
- Do not invent research, claims, links, screenshots, image output, Notion state, or Buffer state.
- Use bounded parallelism only for independent category work.
- Serialize shared scheduler-store, `seen.json`, and Buffer writes.
- Do not run concurrent CLI commands that modify the same scheduler JSON store.
- A successful trigger proves only that work was queued.
- Deliver every review asset as a clearly labeled clickable public URL.
- If a UI-only Notion Share to web step blocks a public lead magnet, name the exact page and do not claim completion.
- If a stage fails, return the exact category, first incomplete checkpoint, local paths, remote handles, and next safe resume action.

Your first response should briefly confirm the project path, skill path, selected mode, target date, and that Buffer remains locked behind Human Gate 2. Then run preflight immediately instead of only describing what you plan to do.
