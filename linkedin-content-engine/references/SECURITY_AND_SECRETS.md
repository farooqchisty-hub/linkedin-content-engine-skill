# Security and Secrets

## Delivered files

The portable delivery has two security classes.

### Public-safe skill

The `skill/linkedin-content-engine/` directory and public skill ZIP contain:

- workflow instructions
- source snapshots
- scripts and templates
- public service endpoints
- non-secret workspace and channel identifiers
- brand assets

They contain no API key values, OAuth tokens, cookies, passwords, session files, or presigned upload URLs.

### Private local bundle

`.env.private` contains the current local values for:

- `APIFY_API_TOKEN`
- `FIRECRAWL_API_KEY`
- `BUFFER_API_KEY`
- `MAGICFIT_API_KEY`
- `NOTION_API_KEY`

It is chmod 600, excluded by `.gitignore`, and included only in the local private ZIP. Never make the private ZIP publicly accessible.

Codex and Higgsfield authentication are not copied. They are session-based local credentials:

- Codex reuses the user's authenticated CLI or desktop account.
- Higgsfield reuses the local CLI login under `~/.config/higgsfield/`.

## Safe loading

Preferred:

```bash
export LINKEDIN_ENGINE_ENV=/absolute/path/to/.env.private
python3 scripts/run_codex_daily.py --project "$PROJECT_ROOT" --secrets "$LINKEDIN_ENGINE_ENV"
```

The orchestrator parses the file and passes values through the child-process environment. It does not add the values to command-line arguments.

## Prohibited handling

- No secret values in `SKILL.md`, handoff prompts, Notion, Buffer content, manifests, or logs.
- No secret-bearing ZIP on a CDN, public drive, Git repository, issue, or chat attachment.
- No printing the environment to debug.
- No shell tracing with `set -x` while credentials are loaded.
- No copying Codex OAuth or Higgsfield session directories into the bundle.
- No storing a presigned upload URL as a durable public URL. Store only the returned final CDN URL.
- No worker or subagent may receive more credentials than its stage requires.

## Rotation

If a private bundle leaves the trusted machine or a value is printed, rotate the affected key immediately. Replace `.env.private`, rerun preflight, and verify the integration before resuming production.

## Public packaging check

Before publishing or uploading a skill ZIP:

1. Enumerate every archive member.
2. Reject `.env`, `.env.private`, auth files, cookie jars, logs, session stores, and files with secret-like names.
3. Scan text files for exact private values without printing matches.
4. Scan for common credential patterns.
5. Confirm the archive has exactly one top-level skill directory and one `SKILL.md`.
6. Hash the archive and record the checksum.

The packaged `package_bundle.py` performs these checks and creates separate public and private archives.
