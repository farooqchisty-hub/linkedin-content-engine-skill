# Apify Actor Reference

All scraping runs cookie-less (no login required). This protects the user's real LinkedIn account from ban risk. Never use a logged-in browser session to scrape LinkedIn or Reddit.

## Auth

Apify key is stored at `~/.apify_key`. Pass as URL parameter `?token=KEY&timeout=280` (NOT as a header). The `run-sync-get-dataset-items` endpoint blocks until the actor finishes and returns the dataset directly.

```
https://api.apify.com/v2/acts/{actor_id}/run-sync-get-dataset-items?token={key}&timeout=280
```

## Actor: LinkedIn post search

**Actor:** `harvestapi~linkedin-post-search` (note: tilde, not slash)
**Input:**
```json
{"searchQueries": ["claude skill ads", "AI ad creative workflow"], "sortBy": "date", "maxPosts": 15}
```
**Output fields:** `content` (post text), `engagement.comments`, `engagement.likes`, `linkedinUrl`, `author.name`, `author.publicIdentifier`, `postedAt`
**Filter:** Keep posts with >=150 comments for "viral" classification. Comment-gate signals: "comment", "I'll send", "DM you", "drop a", "connect".

## Actor: LinkedIn post detail

**Actor:** `apimaestro~linkedin-post-detail`
**Input:**
```json
{"post_urls": ["https://www.linkedin.com/posts/..."]}
```
**Note:** `post_urls` is an array (NOT `post_url`). Use for: (a) scraping own published posts for engagement metrics, (b) scraping reference posts for their banner images. Media at `item.media[].url`.

**Pitfall:** Batch 3-5 URLs at a time. Sending 5+ URLs in one call can cause HTTP 502 (Bad Gateway). Retry with smaller batches.

## Actor: X/Twitter search

**Actor:** `delicious_zebu~ultimate-x-twitter-advanced-search-scraper`
**Input:**
```json
{"searchTerms": ["claude skill ads since:2026-07-03"], "splitMode": "day", "language": "en", "maxTweetsPerTerm": 15}
```
**Critical:** ALWAYS compute the freshness cutoff at runtime and put `since:YYYY-MM-DD` in the query string itself. Never leave a dated discovery script with a hard-coded cutoff. Without a current cutoff, the actor returns stale all-time results and burns tokens post-filtering. `splitMode` must be `day`, `week`, or `month`. Dates parse with `datetime.fromisoformat(t['createdAt'])`.

**Output field names (different from what you might expect):** `fullText` (not `text`), `likeCount` (not `favoriteCount`), `tweetUrl` (not `url`), `authorHandle` (not nested author dict), `authorName`, `repostCount`, `replyCount`, `viewCount`, `createdAt`.

**URL fallback:** Some normalized actor results contain an ID but a null URL. Preserve the tweet ID and reconstruct a reviewable URL as `https://x.com/i/web/status/{id}`. Do this during normalization before deduplication or source manifests are written.

**Do NOT use:** `api-ninja~x-twitter-advanced-search` (ignores queries, returns firehose junk).

## Actor: Reddit (two-step)

**Step 1 (discovery, titles only, NO scores):** `trudax~reddit-scraper-lite`
```json
{"startUrls": [{"url": "https://reddit.com/r/PPC/top/?t=week"}], "maxItems": 90}
```

**Step 2 (upvote verification on shortlist):** `harshmaur~reddit-scraper`
```json
{"startUrls": [{"url": "https://reddit.com/r/.../comments/..."}], "searchPosts": false, "searchComments": false, "maxItems": 5}
```
Output: `upVotes` field on the first item.

**Pitfall:** trudax returns comment entries too (titles starting with `/u/`). Filter these out: `if title.startswith('/u/'): continue`.

**Why two-step:** trudax does NOT return scores. You must verify upvotes on the shortlist with harshmaur. reddit.com blocks direct JSON fetch AND Firecrawl.

## GitHub API (no auth needed, 10 req/min limit)

Search repos: `GET /search/repositories?q={query}+pushed:>{cutoff_date}&sort=stars&order=desc&per_page=10`
Headers: `Accept: application/vnd.github+json`, `User-Agent: hermes`

Read SKILL.md via raw: `raw.githubusercontent.com/{owner}/{repo}/main/{path}` (NOT rate-limited like search).
Check repo freshness: `GET /repos/{owner}/{repo}` returns `created_at` and `pushed_at`.

## HN Algolia

```
curl -sG "https://hn.algolia.com/api/v1/search" --data-urlencode "query=X" --data-urlencode "tags=story" --data-urlencode "numericFilters=created_at_i>$EPOCH"
```
Use `curl -G` with `--data-urlencode`; Python urllib approaches 400'd in testing.
