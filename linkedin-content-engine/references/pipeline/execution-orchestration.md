# Parallel Execution for the Social Content Pipeline

Use this reference when a manual or cron run contains several independent research, writing, design, or QA lanes.

## Default orchestration

1. **Centralize discovery and deduplication.** Run the platform scrapers once, normalize results, and compare against `seen.json` in the parent session.
2. **Freeze the selected source packet.** Give each worker exact source URLs, verified facts, category, trigger, target audience, output paths, and banned patterns.
3. **Delegate independent production lanes in parallel.** Good candidates:
   - Research synthesis for separate post categories
   - Lead-magnet drafting from fixed sources
   - Independent copy QA
   - Banner concept variants
   - Source and claim verification
4. **Keep shared-state side effects in the parent.** The parent should own Notion writes, CDN uploads, `seen.json`, Buffer actions, and final verification unless a worker returns a handle that the parent can read back.
5. **Verify every worker artifact.** Read expected paths, check length and required sections, and validate claims before advancing.

## How to prevent slow or timed-out workers

- Do not ask a subagent to wait on broad Apify scrapes, crawl many networks, and write a long asset in one task.
- Run slow collection centrally or as a tracked background process. Then give workers the resulting source packet.
- Bound each worker: fixed sources, one category, one deliverable, explicit file paths, and a small maximum number of network calls.
- If a worker times out, inspect every expected path before regenerating. A timed-out worker may have written a complete or partial artifact before its final response was lost.
- If no artifact exists, retry once only after narrowing the task to a fixed local source packet and removing broad web research.
- After two timeouts for the same deliverable, stop delegating it. Finish in the parent from verified sources. Repeating the same worker pattern wastes the run budget and risks leaving downstream stages unfinished.
- Reuse valid partial work, but perform the same QA as for parent-created artifacts.

## Quality and speed boundary

Parallelize only independent work. Keep these sequences serialized:

- Discovery before deduplication and topic selection
- Source verification before factual copy
- Final copy before Notion entry creation
- Banner render before visual QA
- Visual QA before CDN upload
- Public URL verification before user review
- Human Gate 2 before Buffer scheduling

## Progress communication

For long manual runs, give short milestone updates after discovery, content, rendering, upload, and Notion creation. State what is finished and what is currently running. Avoid silent waits and avoid repeating a full plan when the user asks why the run is slow.
