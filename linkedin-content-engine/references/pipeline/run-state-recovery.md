# Run State, Recovery, and One-Occurrence Skips

Use this reference when a manual or scheduled content run is interrupted, partially completes, or must replace one scheduled occurrence.

## Never report completion from intent or local files alone

A run is complete only when each required side effect has been read back and verified. Local drafts and rendered images prove production, not handoff.

Maintain a checkpoint ledger for each date and category:

| Stage | Evidence required |
|---|---|
| Discovery | Saved normalized dataset plus counts |
| Selection | Four deduped categories with source URLs |
| Lead magnet | File exists, word count and rules pass |
| Post copy | File exists, 200 to 280 words and rules pass |
| Banner | Two final 2500x2000 images pass visual QA |
| CDN | Public URL returns the expected asset |
| Notion lead magnet | Page ID and URL read back |
| Notion Content Engine | Exact-date rows read back with expected properties |
| `seen.json` | All four slugs and source URLs read back |
| Buffer | No row unless Human Gate 2 approved it |

Write handles such as page IDs, CDN URLs, and database row IDs to a dated manifest as soon as each side effect succeeds. This makes recovery idempotent and prevents duplicate pages or uploads.

## Reconcile before rerunning

When asked what happened or told to rerun:

1. Inspect the scheduler's exact `last_status`, timestamp, and exception.
2. Check running processes so a still-active manual run is not duplicated.
3. Inspect the dated output manifest and expected file paths.
4. Query Notion by exact date and exact post title.
5. Inspect `seen.json` for the dated slugs and source URLs.
6. Inspect Buffer only to confirm whether any draft or schedule side effect exists.
7. Classify the prior run as one of: failed before work, partial production, partial handoff, awaiting Gate 2, or complete.
8. Resume from the first unverified checkpoint. Do not restart discovery if valid deduped production already exists unless the user explicitly asks for a fresh batch.

State the answer plainly. Example: "The run built four drafts and eight banners, but stopped before Notion and `seen.json`. Buffer was untouched."

## Idempotent side effects

Before creating a Notion page or database row, search for an exact title or stored handle. Before uploading, check the manifest for an existing verified CDN URL. Before appending to `seen.json`, dedupe by slug and source URL.

Keep Notion writes, CDN uploads, `seen.json`, and Buffer actions in the parent session. If a worker performs a side effect, require a page ID, URL, or API response handle and read it back in the parent.

## Skip exactly one scheduled occurrence

Use a native skip-occurrence operation when the scheduler supports it. If it does not, the interactive parent session may pause the exact recurring job before the target occurrence and must resume it itself after the window. Never create a cron helper whose task is to list, pause, resume, edit, or remove another cron job because Hermes intentionally removes cron-management tools from cron-run sessions.

1. List jobs and identify the exact job ID. Never guess.
2. Confirm the target date and the current enabled or paused state.
3. Use native skip-occurrence when available.
4. Otherwise pause the job from the interactive parent session, perform the manual replacement, then resume and verify the next normal occurrence from the same interactive session.
5. Deliver no duplicate content for the skipped date.

## Manual replacement run

A request such as "run now instead and skip 5 PM" authorizes the manual pipeline run and the one-occurrence skip. It does not waive Human Gate 2. Build the four-post batch, create Notion review records, and update `seen.json`, but leave Buffer untouched until the user reviews the actual public banner URLs and copy.

## Recovery communication

During a long recovery, send short checkpoint updates. Do not claim the flow is repaired until the repaired side effects have been read back. If tool limits interrupt the run, report the exact verified boundary and leave the task state in progress rather than describing unfinished stages as complete.
