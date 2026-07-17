# Checkpointed Cron Architecture

Use this pattern when one scheduled social-content run is too large for a single agent session.

## Ownership model

1. **Discovery job**
   - Computes the run date in the intended business timezone.
   - Writes `runs/YYYY-MM-DD/manifest.json` atomically.
   - Performs no Notion, CDN, Buffer, or `seen.json` writes.

2. **One production job per category**
   - Reads the manifest or resumes from the existing dated draft plus matching Notion row.
   - Owns only `runs/YYYY-MM-DD/category_X.json` and that category's local and remote artifacts.
   - Reads the checkpoint before every side effect and verifies the destination before retrying.
   - Creates or updates one row, never duplicates it.
   - Never writes shared `seen.json` and never touches Buffer.

3. **Deterministic finalizer**
   - Verifies expected artifact counts, exact image dimensions, public media responses, content type, required Notion fields, DM scripts, lead-magnet links, and absence of Buffer IDs.
   - Exits nonzero on any failure. Empty strings are failures, not missing optional data.
   - Writes `seen.json` once, atomically, only after every category passes.
   - Delivers clearly labeled clickable review URLs only after the audit passes.

## Resume decision tree

For each category:

1. If the dated discovery manifest exists, use its category record.
2. Otherwise, query for both the existing dated local draft and matching remote row.
3. If both exist, treat them as the resumable source and continue from the first incomplete checkpoint.
4. If only one exists, report the mismatch with exact paths and identifiers. Do not create a duplicate.
5. If neither exists, report the missing manifest and resumable artifacts.

Do not write `if manifest missing: fail` before checking the resumable pair. That ordering makes valid partial runs impossible to recover.

## Status semantics

A cron scheduler status of `ok` means the process returned normally. An agent can still return an `ALERT` message while the scheduler marks the run `ok`. Never use scheduler status as the completion gate. Trust the deterministic verifier's exit code and its artifact-level checks.

## Cron sandbox boundary

A cron-run session must not be designed to pause, resume, remove, or create other cron jobs. Cron management belongs to the interactive parent session. Recovery happens through idempotent checkpoints and repeated stage execution, not through a cron helper that manages cron.

## Runtime preflight

- A scheduler profile's gateway must remain alive with a running cron ticker. Service-manager `loaded` status alone is not proof.
- A scheduler-only profile must not reuse messaging tokens already owned by another active profile; isolate or disable those platforms so startup conflicts cannot kill the cron ticker.
- Size `HERMES_CRON_TIMEOUT` for the longest expected period without agent-visible activity, then restart the gateway.
- Resolve a `no_agent` script relative to `workdir`, verify the exact file exists, and execute it directly before scheduling.
- Verify runtime and recovery with `cron-runtime-verification.md`.

## Concurrency rules

- Parallelize category **work** only when categories do not mutate the same file.
- Serialize interactive `cron run`, update, pause, resume, and remove operations. These are shared job-store mutations and concurrent callers can overwrite trigger state.
- A manual `cron run` response only queues the next scheduler tick. Wait for a fresh `last_run_at` and terminal `last_status` before triggering a dependent recovery stage.
- Keep shared writes in the finalizer.
- Keep media generation concurrency below the provider's proven stable limit.
- If a stage is retried, verify remote state before creating anything.

## Completion definition

A daily batch is complete only when the finalizer proves all of the following:

- The expected category count is present.
- Every draft and lead magnet exists.
- Every Notion record is unique and complete.
- Both media fields per category contain publicly fetchable final composites.
- Every final still has the required native dimensions.
- DM scripts and first comments are populated.
- No Buffer ID or publication side effect exists before approval.
- `seen.json` is updated exactly once after all prior checks pass.
