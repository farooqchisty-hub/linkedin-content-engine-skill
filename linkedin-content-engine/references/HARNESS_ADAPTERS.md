# Harness Adapters

The workflow logic is harness-neutral. The harness must provide file access, shell execution, web research, browser automation, image inspection, and network access to the configured APIs.

## OpenAI Codex

### Skill installation

Codex scans `.agents/skills` from the working directory up to the repository root. From the portable bundle:

```bash
bash portable-linkedin-content-engine/install_codex.sh /absolute/path/to/linkedin-engine
```

This installs:

```text
PROJECT_ROOT/.agents/skills/linkedin-content-engine/
```

Restart Codex if the skill does not appear. In Codex CLI or IDE, run `/skills` or type `$` to select it. Explicit invocation is the most reliable:

```text
Use the linkedin-content-engine skill.
```

### Interactive full run

Launch Codex inside the project:

```bash
codex --cd /absolute/path/to/linkedin-engine --search
```

Paste the bundled `HANDOFF_PROMPT.md`, or use:

```text
Use the linkedin-content-engine skill. Run today's scheduled autonomous pipeline through verified Notion review delivery. Stop before Buffer. Use the private environment file named in LINKEDIN_ENGINE_ENV. Do not print secrets.
```

### Non-interactive automation

Official Codex non-interactive mode is `codex exec`. The packaged orchestrator uses separate fresh executions per checkpoint:

```bash
python3 portable-linkedin-content-engine/skill/linkedin-content-engine/scripts/run_codex_daily.py \
  --project /absolute/path/to/linkedin-engine \
  --secrets /absolute/path/to/portable-linkedin-content-engine/.env.private \
  --sandbox danger-full-access \
  --max-parallel 2
```

Why `danger-full-access` is the packaged default:

- the workflow needs live network access
- it reads credential stores under the user's home directory
- it may run Chrome and Higgsfield
- it writes only the configured project and local logs when used as intended

Use it only on the trusted personal machine. On a hardened runner, prefer `workspace-write` plus explicit writable directories and network policy.

The orchestrator passes `--ask-for-approval never`, `--search`, and `--ephemeral`. It saves stdout and stderr per stage and stops on the first failed dependency. Stage 1 is serialized. A/B and C/D run in bounded parallel pairs. The deterministic finalizer runs only after all four category commands exit successfully.

### Daily macOS scheduling

Schedule one wrapper invocation, not six competing job-store mutations. A single daily wrapper starts separate Codex sessions internally.

Generate the launchd file:

```bash
python3 portable-linkedin-content-engine/skill/linkedin-content-engine/scripts/install_launchd.py \
  --project /absolute/path/to/linkedin-engine \
  --bundle /absolute/path/to/linkedin-engine/portable-linkedin-content-engine \
  --hour 15 --minute 30
```

The installer writes a user LaunchAgent that runs daily at 15:30 local time. It does not embed secret values. It passes only the private env file path.

## ChatGPT desktop Codex mode

- Open the LinkedIn engine folder as the working project.
- Confirm the repository-scoped skill is visible.
- Paste `HANDOFF_PROMPT.md`.
- For scheduled operation, use the Codex CLI wrapper or another external scheduler. Desktop chat sessions are not a durable replacement for a process scheduler.

## Claude Code

Place or symlink the skill folder where Claude Code can read it, then add a short `CLAUDE.md` instruction:

```markdown
For LinkedIn content-engine tasks, read `.agents/skills/linkedin-content-engine/SKILL.md` and follow it exactly. Use separate fresh sessions for discovery, each category, and final audit. Never touch Buffer before explicit Human Gate 2 approval.
```

Run one stage per Claude Code invocation. Use the prompt templates under `templates/prompts/`. Inject credentials as environment variables before launch.

## OpenCode or another local agent CLI

Use the generic stage contract:

```bash
AGENT_CMD --cwd "$PROJECT_ROOT" --prompt-file "$SKILL_ROOT/templates/prompts/stage-1-discovery.txt"
AGENT_CMD --cwd "$PROJECT_ROOT" --prompt-file "$SKILL_ROOT/templates/prompts/stage-2A-production.txt"
AGENT_CMD --cwd "$PROJECT_ROOT" --prompt-file "$SKILL_ROOT/templates/prompts/stage-2B-production.txt"
AGENT_CMD --cwd "$PROJECT_ROOT" --prompt-file "$SKILL_ROOT/templates/prompts/stage-2C-production.txt"
AGENT_CMD --cwd "$PROJECT_ROOT" --prompt-file "$SKILL_ROOT/templates/prompts/stage-2D-production.txt"
bash "$PROJECT_ROOT/scripts/finalize_daily_run.sh"
```

Replace `AGENT_CMD` with the harness's non-interactive command. Require nonzero exits on failure, fresh sessions, environment injection, full network access, and project write access.

## Hosted skill upload

OpenAI hosted Agent Skills accept a ZIP containing one top-level folder with exactly one case-insensitive `SKILL.md`. Use the public-safe skill ZIP produced by `package_bundle.py`.

Do not upload the private bundle. Hosted environments will not inherit local files, browser sessions, Codex OAuth, Higgsfield login, or private environment variables. Configure those through the host's secret manager and connectors.

## Scheduler invariants

- Schedule the orchestrator once per day or use native dependent jobs.
- Never issue concurrent scheduler-management writes against a shared JSON job store.
- Category computation may run concurrently because each category owns a separate checkpoint.
- Keep media generation within the provider's proven concurrency limit.
- Finalizer must wait for all categories and fail closed.
- A trigger response proves queueing only. Require a fresh terminal status and finalizer exit code.
- Keep Buffer in a separate, explicitly approved Gate 2 invocation.
