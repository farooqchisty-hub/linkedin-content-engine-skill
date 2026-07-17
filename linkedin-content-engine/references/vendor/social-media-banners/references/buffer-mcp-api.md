# Buffer MCP API for Scheduling Posts

The Buffer MCP server (https://mcp.buffer.com/mcp) uses JSON-RPC over HTTP. The API has several non-obvious parameter requirements that cause silent failures if wrong.

## Connection setup

```python
# Auth: use string concatenation, NOT f-strings (redaction filter mangles f-strings with keys)
auth_val = "Bearer " + buffer_key

# Headers (all three required)
headers = [
    "-H", "Authorization: " + auth_val,
    "-H", "Content-Type: application/json",
    "-H", "Accept: application/json, text/event-stream"  # BOTH required, or HTTP 406
]

# Cookie jar: -c on initialize (write), -b on all subsequent calls (read)
# Without cookies, subsequent calls fail with 401 "Authorization header is required"
```

## Full handshake sequence

1. `initialize` with `protocolVersion: "2024-11-05"` (writes cookies with `-c`)
2. `notifications/initialized` notification (reads cookies with `-b`)
3. `tools/call` with tool name + arguments (reads cookies with `-b`)

## create_post: correct parameter format

**Common mistakes and their fixes:**

| Wrong | Right | Error if wrong |
|---|---|---|
| `channelIds: [id]` (array) | `channelId: id` (singular string) | "Invalid input: expected string, received undefined" |
| `media: [{"url": "...", "type": "image"}]` | `assets: [{"image": {"url": "...", "metadata": {"altText": "..."}}}]` | Media silently not attached. `assets:[]` in response. |
| `status: "draft"` | `saveToDraft: true` | Post created as "scheduled" with a dueAt date, not a draft |
| `organizationId: org` | (do not pass) | "Invalid arguments" validation error |
| (missing `schedulingType`) | `schedulingType: "automatic"` | "Invalid option: expected one of notification, automatic" |

**Correct call:**

```python
mcp_call("tools/call", {
    "name": "create_post",
    "arguments": {
        "channelId": channel_id,           # singular string, NOT array
        "schedulingType": "automatic",      # required, "automatic" or "notification"
        "text": post_text,
        "assets": [{                        # "assets" NOT "media"
            "image": {
                "url": banner_url,
                "metadata": {
                    "altText": "description of the image"  # required
                }
            }
        }],
        "saveToDraft": True                 # NOT "status": "draft"
    }
})
```

## Verifying media is attached

After creating a post, verify with `get_post`:

```python
result = mcp_call("tools/call", {
    "name": "get_post",
    "arguments": {"postId": post_id}
})
result_str = json.dumps(result, default=str)

# Check for empty assets (image not attached)
if '"assets":[]' in result_str:
    print("ERROR: no image attached!")
elif '"assets":[' in result_str:
    print("Image attached")
```

The response field `assets` is an array. Empty array `[]` means no media. Non-empty means media is attached.

## list_posts: response parsing

The `list_posts` response can arrive in TWO formats depending on session state:

1. **SSE format** (when using a fresh cookie file): lines prefixed with `data: `. Parse by splitting on newlines and extracting the JSON after `data: `.

2. **Plain JSON** (when the cookie file already has a valid session from a previous `create_post` or `edit_post` call): the response is a single JSON object with no `data: ` prefix. Parse directly with `json.loads(text)`.

The Python helper function above handles both by checking for `data: ` first, then falling back to plain JSON. If `list_posts` returns 0 results, try switching cookie files or re-initializing the MCP session.

**Querying with status filter:** `list_posts` accepts `status` as an ARRAY of strings, e.g. `["draft"]`, `["scheduled"]`, or `["draft", "scheduled"]`. The response contains `edges` with `node` objects, each having `id`, `status`, `text`, `assets`, `channelId`, `channelService`.

**Verifying media on existing posts:** Parse the response and check each post's `assets` array. Empty `assets: []` means no image attached. Non-empty means media is present.

## Other useful tools

- `get_account` — returns org ID, timezone, current time. Call first.
- `list_channels` — needs `organizationId` arg. Returns channel IDs.
- `list_posts` — needs `organizationId` + `status` as array (e.g., `["draft"]` or `["scheduled"]`)
- `get_post` — needs `postId` only
- `edit_post` — needs `postId`, `schedulingType`, `mode` (all required)
- `delete_post` — needs `postId` only

## Channel IDs

Store channel IDs once and reuse. They don't change.

## LinkedIn first comment

LinkedIn metadata supports `firstComment` to schedule the gate comment automatically:

```python
"metadata": {
    "linkedin": {
        "firstComment": "Comment TRIGGER and make sure we're connected, I'll DM you today"
    }
}
```

## Updating existing drafts with new banners

To replace the banner image on an existing Buffer draft (e.g., after rebuilding banners with new design rules), use `edit_post`:

```python
mcp_call("tools/call", {
    "name": "edit_post",
    "arguments": {
        "postId": post_id,
        "schedulingType": "automatic",    # required
        "mode": "addToQueue",              # required, "addToQueue" or "shareNow"
        "assets": [{
            "image": {
                "url": new_banner_url,
                "metadata": {"altText": "banner description"}
            }
        }],
        "saveToDraft": True                # keeps it as a draft, doesn't schedule
    }
})
```

Pitfall: `edit_post` is NOT called `update_post`. The MCP tool name is `edit_post`, even though the Buffer API action is "updatePost". The `mode` parameter is required (use `"addToQueue"` for drafts). The `schedulingType` is also required even when only updating the image.

## Python helper function

```python
def mcp_call(method, params=None, cookie_file="/tmp/buffer_cookies.txt"):
    payload = json.dumps({"jsonrpc": "2.0", "method": method, "params": params or {}, "id": 1})
    cmd = [
        'curl', '-s', '--max-time', '30', 'https://mcp.buffer.com/mcp',
        '-H', 'Authorization: ' + auth_val,
        '-H', 'Content-Type: application/json',
        '-H', 'Accept: application/json, text/event-stream',
        '-b', cookie_file, '-c', cookie_file,
        '-X', 'POST', '-d', '@-'
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=35, input=payload)
    text = r.stdout
    # Parse SSE response (data: prefix)
    if 'data: ' in text:
        for line in text.split('\n'):
            if line.startswith('data: '):
                try:
                    data = json.loads(line[6:])
                    if 'result' in data:
                        return data['result']
                    elif 'error' in data:
                        return {'error': data['error']}
                except:
                    pass
    # Fallback: try plain JSON
    try:
        return json.loads(text)
    except:
        return {'raw': text[:500]}
```
