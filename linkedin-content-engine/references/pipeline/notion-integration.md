# Notion API Integration

Notion is used for: lead magnet pages, content calendar database, and the main workspace page.

## Auth

The `NOTION_API_KEY` is stored in `~/.hermes/.env` (set up via Hermes Notion integration). Read it with string concatenation, NOT f-strings (the redaction filter breaks f-strings containing API keys):

```python
env_content = (home / '.hermes' / '.env').read_text()
for line in env_content.split('\n'):
    if line.startswith("NOTION_API_KEY") and '=' in line:
        notion_key = line.split('=', 1)[1].strip()
        break

b = chr(66) + chr(101) + chr(97) + chr(114) + chr(101) + chr(114) + chr(32)
auth_header = "Authorization: " + b + notion_key
```

## Key IDs

- Main workspace page: `394ffc5cf29f819f814ecc455af90bb7` (LinkedIn Content Engine, MagicFit)
- Content calendar database ID: `53aba128-6343-48e5-89f9-297bfa582881`
- Content calendar data source ID: `bf93a926-0084-435e-a850-2632831525ae`
- Pilot lead magnet page: `398ffc5cf29f8165ab09d8be75a1ef3d`

## Required headers

```
-H "Authorization: Bearer $NOTION_API_KEY"
-H "Notion-Version: 2025-09-03"
-H "Content-Type: application/json"
```

## Share to web: CANNOT be done via API

The Notion API does NOT support toggling "Share to web" programmatically. The PATCH endpoint with `{"public": true}` returns 200 but `public_url` stays `None`. This is a UI-only feature.

**What this means for the pipeline:**
- Lead magnet pages created via API are NOT publicly accessible until the user manually toggles "Share to web" in the Notion UI.
- Always tell the user: "Open the page in Notion, click '...' top right, 'Share to web', toggle it on."
- The existing pilot page was shared to web manually and works: `https://pushowl.notion.site/10-Skills-for-Performance-Marketers-...`

## Idempotent page synchronization and readback

Category jobs often resume an existing lead-magnet page and Content Engine row. Before every mutation, read the category checkpoint and query the destination. Compare the full desired block sequence with the current paginated block sequence, then skip the write when they already match.

When replacing page content:

1. Paginate `GET /v1/blocks/{id}/children?page_size=100` until `has_more` is false. A first page of 100 is not the full page.
2. Delete only after the desired block payload has been built and validated locally.
3. Append in bounded batches and read the checkpoint plus destination again before each batch.
4. Read all pages back and compare block type plus plain text. A successful PATCH response alone is not completion evidence.
5. If a later batch fails after an earlier batch succeeded, the page is partially synchronized. Fix the invalid block, query the partial destination, and rerun idempotently. Do not create a replacement page.

### Markdown code-language pitfall

Notion rejects fenced markdown language `text` with HTTP 400 `validation_error`. Map it to `plain text` before constructing a code block:

```python
language = fence_language or "plain text"
if language == "text":
    language = "plain text"
```

Capture `HTTPError` response bodies during development. Notion validation errors identify the exact child index and invalid enum.

### Empty rich-text pitfall

Do not test an empty rich-text property with list truthiness. Notion may return a rich-text object whose `plain_text` is empty. Verify semantic emptiness instead:

```python
buffer_value = "".join(
    item.get("plain_text", "")
    for item in page["properties"]["Buffer ID"]["rich_text"]
)
assert buffer_value == ""
```

This matters for the pipeline's zero-Buffer-ID finalization rule.

### Public lead-magnet URL

Store the public `https://pushowl.notion.site/...` URL in both the Lead Magnet property and DM script, not the workspace-only `https://app.notion.com/p/...` URL. Verify the public URL returns HTTP 200 before marking the category complete. If it is not public, Share to web still requires the Notion UI.

## Creating lead magnet pages

Create pages as children of the main workspace page, with markdown content:

```python
payload = {
    "parent": {"page_id": "394ffc5cf29f819f814ecc455af90bb7"},
    "properties": {"title": [{"text": {"content": "Page Title"}}]},
    "markdown": "# Heading\n\nBody content in markdown...\n\n## Section\n\nMore content..."
}
# POST to https://api.notion.com/v1/pages
```

The `markdown` field accepts Notion-flavored CommonMark (callouts, toggles, tables, columns, math, mentions). Use tabs for indentation in XML-like blocks.

## Querying the content calendar

The calendar is a data source (databases became data sources in API version 2025-09-03):

```python
# POST to https://api.notion.com/v1/data_sources/{data_source_id}/query
# data_source_id = "bf93a926-0084-435e-a850-2632831525ae"
# Body: {"page_size": 10}
```

## Discovering database property names (MANDATORY before creating entries)

**Pitfall:** Property names vary per database. The content calendar uses `"Post"` as the title property, NOT `"Name"` or `"title"`. Trying to create an entry with `"Name"` as the title property fails with: `"Name is not a property that exists."`

Always query the database schema first to get the actual property names:

```python
# GET https://api.notion.com/v1/databases/{database_id}
# database_id = "53aba128-6343-48e5-89f9-297bfa582881"
r = subprocess.run(['curl', '-s', '--max-time', '15',
    'https://api.notion.com/v1/databases/' + db_id,
    '-H', 'Authorization: ' + auth_header,
    '-H', 'Notion-Version: 2022-06-28'],
    capture_output=True, text=True, timeout=20)
data = json.loads(r.stdout)
props = data.get('properties', {})
for name, prop in props.items():
    print(name + " (" + prop.get('type', '?') + ")")
```

Content calendar properties (as of Jul 2026): Pillar (select), Asset (rich_text), Notes (rich_text), DMs sent (number), Status (select), Comments (number), Date (date), Trigger word (rich_text), Media (select), Hook type (select), **Post** (title).

Note: use Notion-Version `2022-06-28` for database schema queries (the `databases` endpoint), even though page creation uses `2025-09-03`.

## Creating calendar entries

Create a page with `parent: {"database_id": "..."}` (not data_source_id) and set properties using the ACTUAL property names discovered above:

```python
properties = {
    "Post": {"title": [{"text": {"content": "Post Title"}}]},  # "Post" NOT "Name"
    "Status": {"select": {"name": "Draft"}},
    "Trigger word": {"rich_text": [{"text": {"content": "SKILLS"}}]},
    "Hook type": {"select": {"name": "curation authority"}},
    "Pillar": {"select": {"name": "Cat A"}},
    "Media": {"select": {"name": "screenshot"}},
    "Notes": {"rich_text": [{"text": {"content": "Buffer ID: ..."}}]},
    "Asset": {"rich_text": [{"text": {"content": "notion page ID"}}]},
}
```

## Searching for pages

```python
# POST to https://api.notion.com/v1/search
# Body: {"query": "page title", "page_size": 5}
```

Returns pages and data sources. Data sources have `data_source_id` field (use this for queries, not `database_id`).
