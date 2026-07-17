# LinkedIn Content Engine Agent Skill

A portable Agent Skills compatible workflow for OpenAI Codex, ChatGPT, Claude Code, OpenCode, and other agent harnesses.

## Download

Use the release asset `linkedin-content-engine-skill-public.zip`. The archive contains exactly one top-level `linkedin-content-engine/` skill folder and one `SKILL.md` entry point.

## Install in a repository

Extract or copy the skill to:

```text
.agents/skills/linkedin-content-engine/
```

For a user-level Codex installation, copy it to:

```text
~/.agents/skills/linkedin-content-engine/
```

Restart Codex if the skill is not discovered immediately.

## Use

```text
Use the linkedin-content-engine skill. Run today's scheduled pipeline through verified Notion review delivery. Stop before Buffer and do not print credentials.
```

A complete takeover prompt is included as `HANDOFF_PROMPT.md` and at `linkedin-content-engine/templates/HANDOFF_PROMPT.md`.

## Credentials

This repository and its release archive contain no credential values. Copy `.env.example` to a private environment file and supply:

- `APIFY_API_TOKEN`
- `FIRECRAWL_API_KEY`
- `BUFFER_API_KEY`
- `MAGICFIT_API_KEY`
- `NOTION_API_KEY`

Never commit or upload the populated file.

## Workflow

The skill covers:

- fresh research and A/B/C/D selection
- manifest and category checkpoints
- LinkedIn, first comment, DM, and X copy
- deep lead magnets
- proof screenshots and generated media
- 2500x2000 native media QA
- MagicFit CDN upload
- Notion synchronization and public readback
- deterministic finalization
- Human Gate 2 before Buffer
- Codex CLI orchestration and macOS launchd scheduling
- idempotent recovery and external-state verification

## Security

The release was scanned against the current private credential values before packaging. It contains one `SKILL.md`, no `.env.private`, and no copied Codex or Higgsfield session credentials.
