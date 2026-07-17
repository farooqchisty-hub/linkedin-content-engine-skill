#!/usr/bin/env python3
"""Install a daily macOS LaunchAgent for the Codex checkpoint orchestrator."""

from __future__ import annotations

import argparse
import os
import plistlib
import shutil
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--bundle", required=True)
    parser.add_argument("--hour", type=int, default=15)
    parser.add_argument("--minute", type=int, default=30)
    parser.add_argument("--label", default="com.farooq.linkedin-content-engine.codex")
    parser.add_argument("--load", action="store_true", help="Bootstrap the LaunchAgent after writing it")
    args = parser.parse_args()

    if not 0 <= args.hour <= 23 or not 0 <= args.minute <= 59:
        parser.error("hour or minute out of range")
    project = Path(args.project).expanduser().resolve()
    bundle = Path(args.bundle).expanduser().resolve()
    secrets = bundle / ".env.private"
    runner = bundle / "skill" / "linkedin-content-engine" / "scripts" / "run_codex_daily.py"
    python = Path(sys.executable).resolve()
    codex = shutil.which("codex")
    for path, label in [(project, "project"), (bundle, "bundle"), (secrets, "private environment"), (runner, "runner")]:
        if not path.exists():
            raise SystemExit("Missing " + label + ": " + str(path))
    if not codex:
        raise SystemExit("Codex CLI is not installed or not on PATH")

    log_dir = bundle / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    plist = {
        "Label": args.label,
        "ProgramArguments": [
            str(python),
            str(runner),
            "--project",
            str(project),
            "--secrets",
            str(secrets),
            "--codex",
            codex,
            "--sandbox",
            "danger-full-access",
            "--max-parallel",
            "2",
        ],
        "WorkingDirectory": str(project),
        "StartCalendarInterval": {"Hour": args.hour, "Minute": args.minute},
        "StandardOutPath": str(log_dir / "launchd.stdout.log"),
        "StandardErrorPath": str(log_dir / "launchd.stderr.log"),
        "RunAtLoad": False,
        "ProcessType": "Background",
        "EnvironmentVariables": {
            "LINKEDIN_ENGINE_ENV": str(secrets),
            "PATH": os.environ.get("PATH", "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"),
        },
    }
    destination = Path.home() / "Library" / "LaunchAgents" / (args.label + ".plist")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temp = destination.with_suffix(".plist.tmp")
    with temp.open("wb") as handle:
        plistlib.dump(plist, handle, sort_keys=True)
    os.replace(temp, destination)
    print("Wrote:", destination)

    if args.load:
        domain = "gui/" + str(os.getuid())
        subprocess.run(["launchctl", "bootout", domain, str(destination)], check=False, capture_output=True)
        result = subprocess.run(["launchctl", "bootstrap", domain, str(destination)], check=False)
        if result.returncode != 0:
            return result.returncode
        print("Loaded:", args.label)
    else:
        print("Not loaded. Add --load to bootstrap it now.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
