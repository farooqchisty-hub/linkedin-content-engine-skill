#!/usr/bin/env python3
"""Audit one daily LinkedIn content run from local files through Notion and public URLs."""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

DATA_SOURCE_ID = "399ffc5c-f29f-819e-9111-000be9fed654"
NOTION_VERSION = "2025-09-03"
EXPECTED_CATEGORIES = {"A", "B", "C", "D"}


def notion_key() -> str:
    environment_value = os.environ.get("NOTION_API_KEY", "").strip()
    if environment_value:
        return environment_value
    candidates = [
        Path.home() / ".hermes" / "profiles" / "linkedin" / ".env",
        Path.home() / ".hermes" / ".env",
    ]
    for path in candidates:
        if not path.exists():
            continue
        match = re.search(r"^NOTION_API_KEY\s*=\s*(\S+)\s*$", path.read_text(), re.MULTILINE)
        if match:
            return match.group(1).strip().strip('"').strip("'")
    raise RuntimeError("NOTION_API_KEY was not found")


def request_json(url: str, body: dict, key: str) -> dict:
    headers = {
        "Authorization": "Bearer " + key,
        "Notion-Version": NOTION_VERSION,
        "Content-Type": "application/json",
    }
    request = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read())


def property_value(prop: dict):
    kind = prop.get("type")
    if kind == "title":
        return "".join(item.get("plain_text", "") for item in prop.get("title", []))
    if kind == "rich_text":
        return "".join(item.get("plain_text", "") for item in prop.get("rich_text", []))
    if kind == "select":
        selected = prop.get("select")
        return selected.get("name", "") if selected else ""
    if kind == "status":
        selected = prop.get("status")
        return selected.get("name", "") if selected else ""
    if kind == "url":
        return prop.get("url") or ""
    if kind == "date":
        selected = prop.get("date")
        return selected.get("start", "") if selected else ""
    if kind == "files":
        files = prop.get("files", [])
        if not files:
            return ""
        first = files[0]
        if first.get("type") == "external":
            return first.get("external", {}).get("url", "")
        if first.get("type") == "file":
            return first.get("file", {}).get("url", "")
        return ""
    if kind == "number":
        return prop.get("number")
    if kind == "checkbox":
        return bool(prop.get("checkbox"))
    return None


def check_public_url(url: str) -> dict:
    if not url:
        return {"ok": False, "status": None, "error": "missing URL"}
    headers = {"User-Agent": "Mozilla/5.0"}
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(url, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                status = response.getcode()
                return {"ok": 200 <= status < 400, "status": status, "error": None}
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405):
                continue
            return {"ok": False, "status": exc.code, "error": str(exc)}
        except Exception as exc:
            if method == "HEAD":
                continue
            return {"ok": False, "status": None, "error": str(exc)}
    return {"ok": False, "status": None, "error": "unreachable"}


def png_dimensions(path: Path) -> tuple[int, int] | None:
    try:
        header = path.read_bytes()[:24]
    except OSError:
        return None
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return (int.from_bytes(header[16:20], "big"), int.from_bytes(header[20:24], "big"))


def section_text(text: str, heading: str) -> str:
    match = re.search(
        r"^##\s+" + re.escape(heading) + r"\s*$\n(.*?)(?=^##\s+|\Z)",
        text,
        re.MULTILINE | re.DOTALL | re.IGNORECASE,
    )
    return match.group(1).strip() if match else ""


def validate_checkpoint(project: Path, target_date: str, category: str) -> tuple[dict, list[str]]:
    label = "Category " + category
    failures: list[str] = []
    path = project / "runs" / target_date / ("category_" + category + ".json")
    if not path.exists():
        return {}, [label + " checkpoint is missing: " + str(path)]
    try:
        checkpoint = json.loads(path.read_text())
    except Exception as exc:
        return {}, [label + " checkpoint is invalid JSON: " + str(exc)]

    if checkpoint.get("category") != category:
        failures.append(label + " checkpoint category does not match")
    if checkpoint.get("date") != target_date:
        failures.append(label + " checkpoint date does not match")
    if checkpoint.get("status") != "complete":
        failures.append(label + " checkpoint status is not complete")
    if checkpoint.get("errors"):
        failures.append(label + " checkpoint contains errors")
    if checkpoint.get("buffer_touched") is not False:
        failures.append(label + " touched Buffer before Gate 2")
    if checkpoint.get("seen_json_touched") is not False:
        failures.append(label + " touched seen.json before finalization")

    draft_value = checkpoint.get("draft_path") or checkpoint.get("input_resolution", {}).get("resumable_draft")
    draft_path = project / draft_value if draft_value else None
    if not draft_path or not draft_path.exists():
        failures.append(label + " draft is missing")
    else:
        text = draft_path.read_text()
        linkedin = section_text(text, "LINKEDIN POST")
        first_comment = section_text(text, "FIRST COMMENT")
        dm_script = section_text(text, "DM SCRIPT")
        x_version = section_text(text, "X VERSION")
        if not linkedin:
            failures.append(label + " draft is missing the LinkedIn post")
        else:
            count = len(re.findall(r"\b[\w']+\b", linkedin))
            if count < 200 or count > 280:
                failures.append(label + " LinkedIn post word count is " + str(count) + ", expected 200 to 280")
        if not first_comment:
            failures.append(label + " draft is missing the first comment")
        if not dm_script:
            failures.append(label + " draft is missing the DM script")
        if not x_version:
            failures.append(label + " draft is missing the X version")
        if "—" in text or "–" in text:
            failures.append(label + " draft contains an em dash or en dash")

    lead_value = checkpoint.get("lead_magnet_local_path")
    if not lead_value or not (project / lead_value).exists():
        failures.append(label + " local lead magnet is missing")
    if not checkpoint.get("lead_magnet_public_url"):
        failures.append(label + " public lead magnet URL is missing from checkpoint")
    if not checkpoint.get("notion_row_id") or not checkpoint.get("notion_row_url"):
        failures.append(label + " Notion row ID or URL is missing from checkpoint")

    source_count = checkpoint.get("source_verification", {}).get("count")
    minimum, maximum = (8, 12) if category == "D" else (5, 10)
    if not isinstance(source_count, int) or source_count < minimum or source_count > maximum:
        failures.append(label + " source count is outside " + str(minimum) + " to " + str(maximum))

    media = checkpoint.get("media", {})
    if set(media) != {"media_1", "media_2"}:
        failures.append(label + " checkpoint does not contain exactly media_1 and media_2")
    for media_name in ("media_1", "media_2"):
        item = media.get(media_name, {})
        relative = item.get("path")
        local = project / relative if relative else None
        if not local or not local.exists():
            failures.append(label + " " + media_name + " local file is missing")
        else:
            dimensions = png_dimensions(local)
            if dimensions != (2500, 2000):
                failures.append(label + " " + media_name + " dimensions are not 2500x2000")
        if item.get("width") != 2500 or item.get("height") != 2000:
            failures.append(label + " " + media_name + " checkpoint dimensions are not 2500x2000")
        if item.get("content_type") != "image/png":
            failures.append(label + " " + media_name + " content type is not image/png")
        if item.get("qa") != "pass":
            failures.append(label + " " + media_name + " QA is not pass")
        public_check = check_public_url(item.get("url", ""))
        if not public_check["ok"]:
            failures.append(label + " " + media_name + " public URL is invalid")

    required_steps = checkpoint.get("steps", {})
    if not required_steps or any(value is not True for value in required_steps.values()):
        failures.append(label + " has incomplete production steps")
    return checkpoint, failures


def parse_draft_metadata(path: str, target_date: str) -> dict:
    draft_path = Path(path)
    text = draft_path.read_text()
    title_match = re.search(r"^# Draft:\s*(.+?)\s*\(Cat\s+([A-D])(?:,\s*Lane\s*(\d+))?\)", text, re.MULTILINE)
    trigger_match = re.search(r"^Trigger:\s*([A-Z0-9_-]+)", text, re.MULTILINE)
    if not title_match or not trigger_match:
        raise RuntimeError("could not parse draft metadata from " + str(draft_path))
    prefix = target_date + "_"
    stem = draft_path.stem
    slug = stem[len(prefix):] if stem.startswith(prefix) else stem
    return {
        "slug": slug,
        "category": title_match.group(2),
        "lane": int(title_match.group(3) or 1),
        "date": target_date,
        "trigger": trigger_match.group(1),
        "title": title_match.group(1).strip(),
        "status": "Draft in Notion",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", default=datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat())
    parser.add_argument("--project", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--finalize-seen", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    project = Path(args.project).resolve()
    target_date = args.date
    key = notion_key()
    query_url = "https://api.notion.com/v1/data_sources/" + DATA_SOURCE_ID + "/query"
    body = {
        "filter": {"property": "Date", "date": {"equals": target_date}},
        "page_size": 100,
    }
    notion = request_json(query_url, body, key)

    rows = []
    for result in notion.get("results", []):
        props = {name: property_value(value) for name, value in result.get("properties", {}).items()}
        row = {
            "id": result.get("id"),
            "url": result.get("url"),
            "post": props.get("Post", ""),
            "category": props.get("Category", ""),
            "status": props.get("Status", ""),
            "trigger": props.get("Trigger Word", props.get("Trigger", "")),
            "lead_magnet": props.get("Lead Magnet", ""),
            "media_1": props.get("Media 1") or props.get("Banner 1 Screenshot", ""),
            "media_2": props.get("Media 2") or props.get("Banner 2 Generated", ""),
            "buffer_id": props.get("Buffer ID", ""),
            "dm_script": props.get("DM Script", ""),
        }
        row["public_checks"] = {
            "lead_magnet": check_public_url(row["lead_magnet"]),
            "media_1": check_public_url(row["media_1"]),
            "media_2": check_public_url(row["media_2"]),
        }
        rows.append(row)

    drafts = sorted(glob.glob(str(project / "drafts" / (target_date + "_*.md"))))
    seen_data = json.loads((project / "seen.json").read_text())
    seen_entries = [
        item for item in seen_data.get("published_ideas", []) if item.get("date") == target_date
    ]

    categories = {row["category"] for row in rows}
    failures = []
    checkpoints = {}
    for category in sorted(EXPECTED_CATEGORIES):
        checkpoint, checkpoint_failures = validate_checkpoint(project, target_date, category)
        checkpoints[category] = checkpoint
        failures.extend(checkpoint_failures)
    if len(rows) != 4:
        failures.append("expected 4 Notion rows, found " + str(len(rows)))
    if categories != EXPECTED_CATEGORIES:
        failures.append("Notion categories are " + ",".join(sorted(categories)))
    if len(drafts) != 4:
        failures.append("expected 4 local drafts, found " + str(len(drafts)))

    for row in rows:
        label = row["category"] or row["post"] or row["id"]
        if row["buffer_id"]:
            failures.append(str(label) + " has a Buffer ID before Gate 2")
        if not row["dm_script"]:
            failures.append(str(label) + " is missing the DM script")
        for field, check in row["public_checks"].items():
            if not check["ok"]:
                failures.append(str(label) + " has an invalid " + field + " URL")
        checkpoint = checkpoints.get(row["category"], {})
        if checkpoint:
            media = checkpoint.get("media", {})
            if row["media_1"] != media.get("media_1", {}).get("url"):
                failures.append(str(label) + " Media 1 does not match its checkpoint")
            if row["media_2"] != media.get("media_2", {}).get("url"):
                failures.append(str(label) + " Media 2 does not match its checkpoint")
            if row["lead_magnet"] != checkpoint.get("lead_magnet_public_url"):
                failures.append(str(label) + " lead magnet does not match its checkpoint")
            if row["id"] != checkpoint.get("notion_row_id"):
                failures.append(str(label) + " Notion row ID does not match its checkpoint")

    if args.finalize_seen and not failures:
        try:
            draft_entries = [parse_draft_metadata(path, target_date) for path in drafts]
            if {item["category"] for item in draft_entries} != EXPECTED_CATEGORIES:
                raise RuntimeError("draft categories are incomplete")
            published = seen_data.setdefault("published_ideas", [])
            existing = {
                (item.get("date"), item.get("category"))
                for item in published
            }
            for item in sorted(draft_entries, key=lambda entry: entry["category"]):
                if (item["date"], item["category"]) not in existing:
                    published.append(item)
            temp_path = project / "seen.json.tmp"
            temp_path.write_text(json.dumps(seen_data, indent=2) + "\n")
            os.replace(temp_path, project / "seen.json")
        except Exception as exc:
            failures.append("failed to finalize seen.json: " + str(exc))

    seen_data = json.loads((project / "seen.json").read_text())
    seen_entries = [
        item for item in seen_data.get("published_ideas", []) if item.get("date") == target_date
    ]
    if len(seen_entries) != 4:
        failures.append("expected 4 seen.json entries, found " + str(len(seen_entries)))

    report = {
        "date": target_date,
        "ok": not failures,
        "notion_rows": rows,
        "checkpoints": checkpoints,
        "drafts": drafts,
        "seen_entries": seen_entries,
        "failures": failures,
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print("Daily run audit:", "PASS" if report["ok"] else "FAIL")
        print("Date:", target_date)
        print("Notion rows:", len(rows), "Drafts:", len(drafts), "Seen entries:", len(seen_entries))
        for row in sorted(rows, key=lambda item: item["category"]):
            print(
                row["category"] + ":",
                row["post"],
                "|",
                row["trigger"],
                "|",
                row["status"],
            )
            print("  Notion:", row["url"])
            print("  Lead magnet:", row["lead_magnet"])
            print("  Media 1:", row["media_1"])
            print("  Media 2:", row["media_2"])
        for failure in failures:
            print("FAIL:", failure)

    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
