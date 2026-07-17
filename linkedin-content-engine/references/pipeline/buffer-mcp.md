# Buffer MCP Integration

Buffer uses MCP (JSON-RPC over HTTP), NOT plain GraphQL. Endpoint: `https://mcp.buffer.com/mcp`.

## Auth (critical quirk)

The auth header must be passed as a SINGLE curl argument: `-H "Authorization: Bearer KEY"`. Splitting "Authorization:" and the Bearer value into separate args causes 401 "Authorization header is required".

In Python, build the header via string concatenation, NOT f-strings:
```python
auth_header = "Authorization: " + "Bearer " + buffer_key  # works
auth_header = f"Authorization: Bearer {buffer_key}"        # BROKEN by redaction filter
```

The platform's redaction filter eats the closing quote of f-strings containing the key value, breaking Python syntax silently.

## Cookie jar (required)

- Use `-c cookiejar.txt` on the initialize call (write cookies).
- Use `-b cookiejar.txt` on ALL subsequent calls (read cookies).
- Without cookies, subsequent calls fail with the same 401.

## Accept header

Must include both: `-H "Accept: application/json, text/event-stream"`. Using only `text/event-stream` causes HTTP 406 "Not Acceptable: Client must accept both application/json and text/event-stream".

## Full handshake sequence

1. **Initialize:** POST with `{"jsonrpc":"2.0","method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"hermes","version":"1.0"}},"id":1}`
2. **Notification:** POST `{"jsonrpc":"2.0","method":"notifications/initialized"}` (no id, no response expected)
3. **Tool calls:** POST `{"jsonrpc":"2.0","method":"tools/call","params":{"name":"TOOL_NAME","arguments":{...}},"id":N}`

## Key tools (15 available)

- `get_account` - Returns org ID, timezone, currentTime. Call first.
- `list_channels` - Needs `{"organizationId":"..."}` arg.
- `list_posts` - Needs `organizationId`; `status` must be an array such as `["draft", "scheduled"]`, never a string.
- `create_post` - Schedule or draft a post. See below.
- `get_post` / `edit_post` / `delete_post` - Manage existing posts.

## Auditing local content coverage

Before creating drafts, reconcile local post copy against Buffer so reruns neither duplicate existing drafts nor silently strand finished content.

**Live `list_posts` response shape, verified 2026-07-16:**
- Request up to 100 with `first: 100`; the older `page`/`size` shape is not the live schema.
- Paginate with `after: pageInfo.endCursor` while `pageInfo.hasNextPage` is true.
- Results are under `edges[].node`, not `posts`, `items`, or `data`.
- Query every relevant state when auditing coverage: `draft`, `needs_approval`, `scheduled`, `sending`, `sent`, and `error`.
- Sort with `[{"field":"createdAt","direction":"desc"}]` for predictable output.
- An MCP tool error can arrive inside a successful HTTP 200 response. Inspect `result.content[0].text` and `isError`; never interpret a parser fallback or empty array as proof that Buffer has no posts.

Run the packaged read-only audit instead of hand-comparing files:

```bash
export BUFFER_API_KEY="..."
python scripts/audit_buffer_coverage.py \
  --project-dir /absolute/path/to/content-engine \
  --organization-id ORG_ID \
  --channel-id CHANNEL_ID
```

The script scans `drafts/*.md`, fetches all Buffer pages and statuses, and reports matched and unmatched copy. Review unmatched files before pushing anything: old alternatives, abandoned experiments, and superseded drafts are not automatically publishable. Separately inventory lead magnets that have no post-copy file; do not count them as Buffer-ready drafts.

For every supposed draft, read back and verify `status == "draft"`, `dueAt is None`, and `sentAt is None`. Also compare the Buffer text to the current local file because local factual corrections can leave an older Buffer draft stale.

## Creating a post (scheduled or draft)

Use the live MCP schema, not older `media` or `status` fields:

```python
arguments = {
    "channelId": "6a4fd8c140483446288a7234",  # LinkedIn
    "text": "Post copy here...",
    "schedulingType": "automatic",
    "mode": "addToQueue",
    "assets": [
        {
            "image": {
                "url": "https://cdn-url.png",
                "metadata": {
                    "altText": "Accessible description",
                    "dimensions": {"width": 2500, "height": 2000}
                }
            }
        }
    ],
    "metadata": {
        "linkedin": {"firstComment": "Comment TRIGGER and make sure we're connected..."}
    },
    "saveToDraft": True
}
```

**Critical parameter names (live schema verified 2026-07-15):**
- `channelId` is a singular string returned by `list_channels`.
- `assets` is the media field. The older `media` field is ignored.
- Each image asset is shaped as `{"image":{"url":"...","metadata":{"altText":"...","dimensions":{"width":2500,"height":2000}}}}`.
- `schedulingType` is required. Use `"automatic"` for LinkedIn and X.
- `mode` defaults to `"addToQueue"`; pass it explicitly on edits.
- `saveToDraft: True` keeps the post unscheduled. The older `status: "draft"` field is not part of the live schema and is ignored, which can assign a publishing time.

**For scheduled posts (with a date):**
```python
arguments = {
    "channelId": "6a4fd8c140483446288a7234",
    "text": "Post copy here...",
    "schedulingType": "automatic",
    "mode": "customScheduled",
    "dueAt": "2026-07-11T09:00:00+05:30",
    "assets": [
        {"image": {"url": "https://cdn-url.png", "metadata": {"altText": "Accessible description"}}}
    ],
    "metadata": {
        "linkedin": {"firstComment": "Comment TRIGGER and make sure we're connected..."}
    }
}
```

## Editing or moving a post to drafts

`edit_post` requires `postId`, `schedulingType`, and `mode`. It must also include the current text or assets. To move an already queued post into drafts while preserving its copy and images:

```python
arguments = {
    "postId": "POST_ID",
    "schedulingType": "automatic",
    "mode": "addToQueue",
    "text": current_text,
    "assets": current_assets,
    "saveToDraft": True
}
```

Always read the post back with `get_post` and verify `status == "draft"`, `dueAt is None`, `sentAt is None`, and the expected asset count.

## Channel IDs

- Organization: `6a4fd5a08706ff6178531e0a`
- LinkedIn: `6a4fd8c140483446288a7234` (farooqchisty)
- X/Twitter: `6a4fd65440483446288a63a6` (farooqsheik)

Account timezone: Asia/Kolkata (UTC+5:30). Always use this offset for dueAt. Call `get_account` to get `currentTime` as the "now" reference for relative times.
