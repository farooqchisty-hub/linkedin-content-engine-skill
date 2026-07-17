# Cron Runtime Verification and Recovery

Use this runbook to prove that a checkpointed content pipeline will actually fire, finish, audit, and deliver. Cron definitions existing on disk are not sufficient evidence.

## 1. Isolate a scheduler-only profile

When another Hermes profile already owns Telegram, Slack, WhatsApp, or another messaging connection, the scheduler profile must not reuse the same platform credentials. Duplicate bot/app tokens can make the second gateway crash-loop before its cron ticker starts.

For the scheduler profile:

1. Preserve model, OAuth, API, and pipeline credentials.
2. Remove only messaging-platform credentials from that profile's `.env`; make a private backup first and never print credential values.
3. Explicitly disable any config-driven platform that remains enabled, for example:
   ```bash
   hermes --profile <profile> config set platforms.whatsapp.enabled false
   ```
4. Restart that profile's gateway.
5. Verify the newest gateway log says both that no messaging platforms are enabled and that the gateway will continue for cron execution.

Do not stop after checking that launchd/systemd loaded the service. A loaded service can still be crash-looping. Require all three signals:

- a live, stable gateway PID;
- `hermes --profile <profile> cron status` reports that jobs will fire automatically;
- the newest log contains `Cron ticker started` after the last restart and no later startup conflict.

## 2. Size the cron inactivity timeout for real production tools

Hermes cron uses an inactivity timeout, historically controlled by `HERMES_CRON_TIMEOUT`; the default can be too short for image generation, browser automation, or a long terminal command that produces no intermediate agent activity.

For long production stages, set a bounded value such as:

```dotenv
HERMES_CRON_TIMEOUT=3600
```

Then restart the profile gateway so the service receives the new environment. Prefer a realistic bounded value over disabling the timeout entirely. This is distinct from a terminal command's own timeout.

## 3. Validate script-mode finalizers before scheduling

For a `no_agent` cron job:

- `script` is resolved relative to the configured `workdir` unless it is absolute.
- Store the exact existing relative path, not a remembered filename.
- Run the script directly from `workdir` before trusting cron.
- A failing audit must exit nonzero and print precise missing fields or URLs.
- Empty stdout means silent delivery; non-empty stdout is delivered verbatim.

A good finalizer is deterministic and checks every category, local draft, remote row, lead magnet, both public media fields, dimensions, DM script, and absence of premature Buffer IDs before atomically updating `seen.json`.

## 4. Serialize cron mutations

Do not issue `cron run`, `cron update`, pause, resume, or remove operations concurrently against the same profile. These commands mutate one shared job store; parallel writers can overwrite each other's trigger state even though every CLI invocation reports success.

Trigger recovery stages one at a time:

1. Read and save the job's current `last_run_at`.
2. Run `hermes --profile <profile> cron run <job-id>`.
3. Wait for a new `last_run_at` and non-null `last_status`.
4. Require `last_status == ok` before triggering the next dependent recovery stage.
5. After all production stages, trigger the deterministic finalizer.

Parallel category execution is valid when produced by the scheduler's normal architecture and shared-state ownership is respected. The prohibition here is specifically on parallel **cron-management writes** from multiple CLI/tool calls.

## 5. Interpret a manual trigger correctly

`cron run` queues the job for the next scheduler tick; it does not wait for the agent or script to finish. The CLI message `Triggered job` proves only that the trigger was recorded.

During execution, `next_run_at` may already show the next regular schedule while `last_run_at` is still unchanged. Treat the run as complete only after the job store records a new `last_run_at` and `last_status`. For deeper diagnosis, inspect the newest cron session in the profile state database or session history, but do not expose message contents containing credentials.

## 6. End-to-end acceptance evidence

Call the flow working only when all of these are true:

- Gateway remains alive after restart.
- Cron ticker is running.
- Every intended stage records a fresh completed run.
- Category checkpoints and remote records agree.
- The deterministic finalizer exits zero.
- All review assets are publicly fetchable and presented as clearly labeled clickable URLs.
- Delivery reaches the intended origin/channel, with `last_delivery_error` empty.

If the final audit fails, report `working up to <checkpoint>` rather than saying the flow works. Name the exact categories and missing fields, then resume only those stages idempotently.
