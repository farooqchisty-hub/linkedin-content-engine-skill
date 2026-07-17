#!/usr/bin/env python3
"""Validate a LinkedIn Content Engine installation without printing secrets."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

REQUIRED_PROJECT_FILES = [
    "RULES.md",
    "TOOLS.md",
    "PIPELINE.md",
    "config.json",
    "seen.json",
    "references/STYLE_DNA.md",
]
REQUIRED_SECRETS = [
    "APIFY_API_TOKEN",
    "FIRECRAWL_API_KEY",
    "BUFFER_API_KEY",
    "MAGICFIT_API_KEY",
    "NOTION_API_KEY",
]
LEGACY_FILES = {
    "APIFY_API_TOKEN": ".apify_key",
    "FIRECRAWL_API_KEY": ".firecrawl_key",
    "BUFFER_API_KEY": ".buffer_key",
    "MAGICFIT_API_KEY": ".magicfit_key",
}


def load_env(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        name = name.strip()
        value = value.strip().strip('"').strip("'")
        if name and name not in os.environ:
            os.environ[name] = value


def notion_legacy_available() -> bool:
    paths = [
        Path.home() / ".hermes" / "profiles" / "linkedin" / ".env",
        Path.home() / ".hermes" / ".env",
    ]
    for path in paths:
        if not path.exists():
            continue
        for raw in path.read_text().splitlines():
            if raw.strip().startswith("NOTION_API_KEY=") and raw.split("=", 1)[1].strip():
                return True
    return False


def command_version(command: str, args: list[str]) -> dict:
    resolved = shutil.which(command)
    if not resolved:
        return {"available": False, "path": None}
    result = subprocess.run(
        [resolved, *args],
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    text = (result.stdout or result.stderr).strip().splitlines()
    return {
        "available": result.returncode == 0,
        "path": resolved,
        "version": text[0][:200] if text else "",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--secrets")
    parser.add_argument("--require-codex", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    project = Path(args.project).expanduser().resolve()
    skill_root = Path(__file__).resolve().parents[1]
    secrets_path = Path(args.secrets).expanduser().resolve() if args.secrets else None
    if secrets_path:
        load_env(secrets_path)

    missing_project = [name for name in REQUIRED_PROJECT_FILES if not (project / name).exists()]
    missing_skill = [
        name
        for name in [
            "SKILL.md",
            "references/WORKFLOW.md",
            "references/HARNESS_ADAPTERS.md",
            "scripts/audit_daily_run.py",
            "scripts/finalize_daily_run.sh",
            "templates/prompts/stage-1-discovery.txt",
            "templates/prompts/stage-2A-production.txt",
            "templates/prompts/stage-2B-production.txt",
            "templates/prompts/stage-2C-production.txt",
            "templates/prompts/stage-2D-production.txt",
        ]
        if not (skill_root / name).exists()
    ]

    credential_status = {}
    for name in REQUIRED_SECRETS:
        present = bool(os.environ.get(name, "").strip())
        source = "environment" if present else "missing"
        if not present and name in LEGACY_FILES:
            legacy = Path.home() / LEGACY_FILES[name]
            present = legacy.exists() and bool(legacy.read_text().strip())
            source = str(legacy) if present else "missing"
        if not present and name == "NOTION_API_KEY" and notion_legacy_available():
            present = True
            source = "Hermes profile env"
        credential_status[name] = {"present": present, "source": source}

    private_permissions = None
    if secrets_path and secrets_path.exists():
        mode = stat.S_IMODE(secrets_path.stat().st_mode)
        private_permissions = {
            "octal": oct(mode),
            "safe": mode & 0o077 == 0,
        }

    tools = {
        "python3": command_version("python3", ["--version"]),
        "node": command_version("node", ["--version"]),
        "npm": command_version("npm", ["--version"]),
        "codex": command_version("codex", ["--version"]),
    }
    higgs_path = shutil.which("higgsfield") or shutil.which("hf")
    if not higgs_path:
        for candidate in (Path.home() / ".local" / "bin" / "higgsfield", Path.home() / ".local" / "bin" / "hf"):
            if candidate.exists():
                higgs_path = str(candidate)
                break
    tools["higgsfield"] = {"available": bool(higgs_path), "path": higgs_path}
    chrome_paths = [
        Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
        Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
    ]
    chrome = next((path for path in chrome_paths if path.exists()), None)
    tools["chrome"] = {"available": chrome is not None, "path": str(chrome) if chrome else None}

    playwright_ok = (project / "node_modules" / "playwright").exists()
    if not playwright_ok and tools["node"]["available"]:
        check = subprocess.run(
            [tools["node"]["path"], "-e", "require('playwright'); console.log('ok')"],
            cwd=project,
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        playwright_ok = check.returncode == 0
    tools["playwright"] = {"available": playwright_ok}

    required_tools = ["python3", "node", "npm", "higgsfield", "chrome", "playwright"]
    if args.require_codex:
        required_tools.append("codex")
    missing_tools = [name for name in required_tools if not tools[name]["available"]]
    missing_credentials = [name for name, item in credential_status.items() if not item["present"]]

    failures = []
    if missing_project:
        failures.append("missing project files")
    if missing_skill:
        failures.append("missing skill files")
    if missing_credentials:
        failures.append("missing credentials")
    if missing_tools:
        failures.append("missing tools")
    if private_permissions and not private_permissions["safe"]:
        failures.append("private credential file permissions are too broad")

    report = {
        "ok": not failures,
        "project": str(project),
        "skill_root": str(skill_root),
        "secrets_file": str(secrets_path) if secrets_path else None,
        "private_permissions": private_permissions,
        "missing_project_files": missing_project,
        "missing_skill_files": missing_skill,
        "credentials": credential_status,
        "tools": tools,
        "missing_tools": missing_tools,
        "failures": failures,
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print("LinkedIn Content Engine preflight:", "PASS" if report["ok"] else "FAIL")
        print("Project:", project)
        print("Skill:", skill_root)
        print("Credentials present:", sum(1 for item in credential_status.values() if item["present"]), "/", len(REQUIRED_SECRETS))
        for failure in failures:
            print("FAIL:", failure)
        for name in missing_project:
            print("  missing project file:", name)
        for name in missing_skill:
            print("  missing skill file:", name)
        for name in missing_credentials:
            print("  missing credential:", name)
        for name in missing_tools:
            print("  missing tool:", name)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
