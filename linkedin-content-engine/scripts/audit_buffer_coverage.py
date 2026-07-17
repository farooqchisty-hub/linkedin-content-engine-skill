#!/usr/bin/env python3
"""Audit local markdown post drafts against all posts in a Buffer channel.

Required environment variable:
  BUFFER_API_KEY

Example:
  python scripts/audit_buffer_coverage.py \
    --project-dir /path/to/content-engine \
    --organization-id 0123456789abcdef01234567 \
    --channel-id 0123456789abcdef01234567

Prints JSON only. It never creates, edits, schedules, or publishes posts.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import urllib.request
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

MCP_URL = "https://mcp.buffer.com/mcp"
ALL_STATUSES = ["draft", "needs_approval", "scheduled", "sending", "sent", "error"]


def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def extract_post(markdown: str) -> tuple[str, str]:
    lines = markdown.splitlines()
    title = next((line[2:].strip() for line in lines if line.startswith("# ")), "")
    starts = []
    for index, line in enumerate(lines):
        lower = line.lower().strip()
        if lower.startswith("## ") and "post" in lower and not any(
            excluded in lower for excluded in ("first comment", "x post")
        ):
            starts.append(index + 1)
    start = starts[0] if starts else 0
    body: list[str] = []
    for line in lines[start:]:
        if body and (line.startswith("## ") or line.startswith("# ") or line.strip() == "---"):
            break
        if not line.startswith(("Trigger:", "Lead magnet:", "MagicFit slot:")):
            body.append(line)
    return title, "\n".join(body).strip()


class BufferMCP:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.session_id: str | None = None
        self.request_id = 1

    @staticmethod
    def _decode(body: str) -> dict[str, Any]:
        try:
            return json.loads(body)
        except json.JSONDecodeError:
            events = []
            for line in body.splitlines():
                if line.startswith("data:"):
                    try:
                        events.append(json.loads(line[5:].strip()))
                    except json.JSONDecodeError:
                        pass
            if not events:
                raise RuntimeError("Buffer returned neither JSON nor parseable SSE")
            return events[-1]

    def call(self, method: str, params: dict[str, Any] | None = None, notification: bool = False):
        payload: dict[str, Any] = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            payload["params"] = params
        if not notification:
            payload["id"] = self.request_id
            self.request_id += 1
        headers = {
            "Authorization": "Bearer " + self.api_key,
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        }
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        request = urllib.request.Request(
            MCP_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=60) as response:
            self.session_id = response.headers.get("mcp-session-id") or self.session_id
            raw = response.read().decode("utf-8")
        if notification and not raw.strip():
            return {}
        return self._decode(raw)

    def initialize(self) -> None:
        self.call(
            "initialize",
            {
                "protocolVersion": "2025-03-26",
                "capabilities": {},
                "clientInfo": {"name": "buffer-coverage-audit", "version": "1.0"},
            },
        )
        self.call("notifications/initialized", {}, notification=True)

    def list_all_posts(self, organization_id: str, channel_id: str) -> list[dict[str, Any]]:
        posts: list[dict[str, Any]] = []
        after = None
        while True:
            arguments: dict[str, Any] = {
                "organizationId": organization_id,
                "channelIds": [channel_id],
                "status": ALL_STATUSES,
                "first": 100,
                "sort": [{"field": "createdAt", "direction": "desc"}],
            }
            if after:
                arguments["after"] = after
            response = self.call(
                "tools/call", {"name": "list_posts", "arguments": arguments}
            )
            content = response.get("result", {}).get("content", [])
            if not content:
                raise RuntimeError("Buffer list_posts returned no content")
            result = json.loads(content[0].get("text", "{}"))
            posts.extend(edge.get("node", {}) for edge in result.get("edges", []))
            page = result.get("pageInfo", {})
            if not page.get("hasNextPage"):
                return posts
            after = page.get("endCursor")
            if not after:
                raise RuntimeError("Buffer said another page exists but returned no endCursor")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-dir", required=True)
    parser.add_argument("--organization-id", required=True)
    parser.add_argument("--channel-id", required=True)
    parser.add_argument("--threshold", type=float, default=0.72)
    args = parser.parse_args()

    api_key = os.environ.get("BUFFER_API_KEY")
    if not api_key:
        raise SystemExit("BUFFER_API_KEY is required")

    client = BufferMCP(api_key)
    client.initialize()
    posts = client.list_all_posts(args.organization_id, args.channel_id)

    rows = []
    pattern = str(Path(args.project_dir) / "drafts" / "*.md")
    for filename in sorted(glob.glob(pattern)):
        markdown = Path(filename).read_text(encoding="utf-8")
        title, local_text = extract_post(markdown)
        local_normalized = normalize(local_text)
        scored = []
        for post in posts:
            remote_text = post.get("text") or ""
            remote_normalized = normalize(remote_text)
            ratio = (
                SequenceMatcher(None, local_normalized[:3000], remote_normalized[:3000]).ratio()
                if local_normalized and remote_normalized
                else 0.0
            )
            prefix = " ".join(local_normalized.split()[:12])
            if prefix and prefix in remote_normalized:
                ratio = max(ratio, 0.95)
            scored.append((ratio, post))
        ratio, best = max(scored, key=lambda item: item[0]) if scored else (0.0, {})
        rows.append(
            {
                "file": Path(filename).name,
                "title": title,
                "matched": ratio >= args.threshold,
                "similarity": round(ratio, 3),
                "bufferId": best.get("id"),
                "bufferStatus": best.get("status"),
                "bufferOpening": (best.get("text") or "").split("\n")[0][:120],
            }
        )

    output = {
        "bufferPostCount": len(posts),
        "statusCounts": {
            status: sum(1 for post in posts if post.get("status") == status)
            for status in ALL_STATUSES
        },
        "localDraftCount": len(rows),
        "matchedCount": sum(row["matched"] for row in rows),
        "unmatchedCount": sum(not row["matched"] for row in rows),
        "unmatched": [row for row in rows if not row["matched"]],
        "matched": [row for row in rows if row["matched"]],
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
