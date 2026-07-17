# Notion Unified Database & Cron Job

## Unified "Content Engine | Hermes" database

All pipeline content lives in ONE database (not separate pages). The user-facing name is **Content Engine | Hermes**. Database ID: `399ffc5c-f29f-8137-8bb2-df8e4cbf0a9f`. Parent page: `394ffc5cf29f819f814ecc455af90bb7`. Always use the stable database ID in automation, because the display name may change.

### Properties (only the most important columns)

| Property | Type | Purpose |
|---|---|---|
| Post | title | Post title |
| Category | select | A / B / C / D |
| Status | select | Idea / Draft / Ready / Scheduled / Sent / Killed |
| Trigger | rich_text | Comment-gate trigger word (SKILLS, FATIGUE, etc.) |
| Hook Type | select | I-built, credibility-number, bold-claim, curation-authority, out-of-the-loop, borrowed-authority |
| Banner 1 Screenshot | url | Screenshot-variant banner CDN URL |
| Banner 2 Generated | url | Higgsfield-generated banner CDN URL |
| Lead Magnet | url | Notion lead magnet page public URL |
| Buffer ID | rich_text | Buffer post ID (for scheduling reference) |
| Date | date | Planned publish date |
| DM Script | rich_text | Copy-paste DM script for commenters (includes lead magnet link + MagicFit plug) |

### DM script format

Every entry has a "DM Script" column with a crisp, copy-paste-ready message:

```
Hey [name], here's the [short title] you asked for: [lead magnet link]

Also giving away 100 free MagicFit credits to scale your ad creatives. Claim here: https://magicfit.pushowl.com/signup?r=MAGIC3MJXK7K5J9PW
```

- MagicFit plug goes in ALL DM scripts regardless of lane (updated 2026-07-13)
- Replace [name] with commenter's name, [short title] with stripped post title, [lead magnet link] with the pushowl.notion.site URL

### Adding post copy as page content

Database entries ARE pages. To add the full post copy (200-280 words) to a database entry's page body:

1. Create the database row via POST `/v1/pages` with `parent: {database_id: db_id}` and properties.
2. Add post copy as paragraph blocks via PATCH `/v1/blocks/{page_id}/children` with `{"children": [...]}`.
3. Each paragraph is a separate block: `{"object": "block", "type": "paragraph", "paragraph": {"rich_text": [{"type": "text", "text": {"content": "paragraph text"}}]}}`.
4. Max 100 blocks per request, 2000 chars per text content. Split post copy by double-newline into paragraphs.

Pitfall: The `markdown` field only works on page CREATION (POST `/v1/pages` with Notion-Version: 2025-09-03), NOT on page update (PATCH). For adding content to an existing page, use the blocks API.

## Daily cron job

A cron job runs the full pipeline daily at 5 PM IST (`0 17 * * *`). The cron job:
- Builds all 4 posts autonomously (no human gate 1)
- Creates lead magnets, post copies, and 2 banner options each
- Adds to Notion Content Engine database
- Does NOT push to Buffer (user reviews and manually requests scheduling)
- Delivers output to the origin chat only (not Slack)

### Cron job reliability and provider preflight

The cron runs in a fresh session with no conversation context. It can fail before the first content step if model routing is misconfigured, or later if the workflow exceeds its run limits.

Before relying on the next scheduled run:

1. Inspect the last result with `hermes cron list --all`. This displays the exact exception even when no cron session was created.
2. Confirm the required OAuth credential exists with `hermes auth list`.
3. For OpenAI Codex OAuth, use provider **`openai-codex`**, not `openai`. Use the canonical model ID without an `openai/` prefix, for example `gpt-5.6-sol`.
4. Pin the provider and model on the cron job itself instead of only inheriting the profile. This prevents an unrelated profile-model change from breaking the content run.
5. Run a one-message smoke test against the same provider/model before the next scheduled execution. Treat the configuration as verified only when the model returns the expected token.
6. If the failure happened during provider initialization, no discovery, drafts, banners, Notion rows, or Buffer changes were produced. Do not report partial content artifacts unless they are verified on disk or through the target API.

Known later-stage failure modes:
- The agent may not read the pipeline files correctly
- Image generation may time out under parallel load
- The full pipeline (discovery + 4 lead magnets + 8 banners + Notion) may exceed run/tool limits

If a later-stage run stops partway through, inspect its cron session and existing artifacts before resuming manually. Continue from verified outputs rather than rebuilding completed assets.

### Updating existing Buffer drafts with new banners

To update an existing Buffer draft with a new banner image (e.g., after rebuilding banners with new design rules):

```python
# edit_post requires schedulingType and mode
mcp_call("tools/call", {
    "name": "edit_post",
    "arguments": {
        "postId": post_id,
        "schedulingType": "automatic",
        "mode": "addToQueue",
        "assets": [{"image": {"url": new_banner_url, "metadata": {"altText": "banner description"}}}],
        "saveToDraft": True
    }
})
```

This replaces the old banner with the new one while keeping the post text and draft status.
