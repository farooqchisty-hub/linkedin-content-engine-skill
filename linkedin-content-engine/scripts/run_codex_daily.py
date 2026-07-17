#!/usr/bin/env python3
"""Run the checkpointed LinkedIn pipeline as separate Codex CLI sessions."""

from __future__ import annotations

import argparse
import concurrent.futures
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


def load_env(path: Path, env: dict[str, str]) -> None:
    if not path.exists():
        raise RuntimeError("private environment file not found: " + str(path))
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        env[name.strip()] = value.strip().strip('"').strip("'")


def final_message_ok(path: Path) -> bool:
    if not path.exists():
        return False
    text = path.read_text().strip()
    return text == "[SILENT]" or ("[SILENT]" in text and "ALERT:" not in text)


def run_stage(
    codex: str,
    project: Path,
    prompt_file: Path,
    label: str,
    target_date: str,
    sandbox: str,
    env: dict[str, str],
    log_dir: Path,
    dry_run: bool,
) -> tuple[str, int, str]:
    prompt = (
        "Use the linkedin-content-engine skill. Target run date: "
        + target_date
        + " in Asia/Kolkata. Do not print or paste credentials.\n\n"
        + prompt_file.read_text()
    )
    output_path = log_dir / (label + ".final.txt")
    stdout_path = log_dir / (label + ".stdout.log")
    stderr_path = log_dir / (label + ".stderr.log")
    command = [
        codex,
        "exec",
        "--ephemeral",
        "--ask-for-approval",
        "never",
        "--sandbox",
        sandbox,
        "--search",
        "--cd",
        str(project),
        "--output-last-message",
        str(output_path),
        prompt,
    ]
    if dry_run:
        print("DRY RUN:", label, "->", codex, "exec", "--sandbox", sandbox, "--cd", str(project))
        return label, 0, "dry-run"
    print("START:", label, flush=True)
    with stdout_path.open("w") as stdout, stderr_path.open("w") as stderr:
        result = subprocess.run(command, cwd=project, env=env, stdout=stdout, stderr=stderr, check=False)
    if result.returncode != 0:
        return label, result.returncode, "codex process failed; inspect " + str(stderr_path)
    if not final_message_ok(output_path):
        return label, 2, "stage did not return [SILENT]; inspect " + str(output_path)
    print("PASS:", label, flush=True)
    return label, 0, "ok"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--secrets", required=True)
    parser.add_argument("--date")
    parser.add_argument("--codex", default="codex")
    parser.add_argument("--sandbox", choices=["workspace-write", "danger-full-access"], default="danger-full-access")
    parser.add_argument("--max-parallel", type=int, choices=[1, 2], default=2)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--skip-preflight", action="store_true")
    args = parser.parse_args()

    project = Path(args.project).expanduser().resolve()
    secrets = Path(args.secrets).expanduser().resolve()
    skill_root = Path(__file__).resolve().parents[1]
    prompt_root = skill_root / "templates" / "prompts"
    target_date = args.date or datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat()
    log_dir = project / "runs" / target_date / "codex-automation"
    log_dir.mkdir(parents=True, exist_ok=True)

    codex = shutil.which(args.codex) or (args.codex if Path(args.codex).exists() else None)
    if not codex and not args.dry_run:
        print("FAIL: Codex CLI not found. Install it or pass --codex.")
        return 1
    codex = codex or args.codex

    env = os.environ.copy()
    try:
        load_env(secrets, env)
    except Exception as exc:
        print("FAIL:", exc)
        return 1
    env["LINKEDIN_ENGINE_ENV"] = str(secrets)
    env["PROJECT_ROOT"] = str(project)
    env["PYTHONUNBUFFERED"] = "1"

    if not args.skip_preflight:
        preflight = [
            sys.executable,
            str(skill_root / "scripts" / "preflight.py"),
            "--project",
            str(project),
            "--secrets",
            str(secrets),
        ]
        if not args.dry_run:
            preflight.append("--require-codex")
        result = subprocess.run(preflight, cwd=project, env=env, check=False)
        if result.returncode != 0:
            return result.returncode

    stage1 = run_stage(
        codex,
        project,
        prompt_root / "stage-1-discovery.txt",
        "stage-1-discovery",
        target_date,
        args.sandbox,
        env,
        log_dir,
        args.dry_run,
    )
    if stage1[1] != 0:
        print("FAIL:", stage1[0], stage1[2])
        return stage1[1]

    category_files = {
        "category-A": prompt_root / "stage-2A-production.txt",
        "category-B": prompt_root / "stage-2B-production.txt",
        "category-C": prompt_root / "stage-2C-production.txt",
        "category-D": prompt_root / "stage-2D-production.txt",
    }
    for pair in [("category-A", "category-B"), ("category-C", "category-D")]:
        failures = []
        if args.max_parallel == 1:
            results = [
                run_stage(codex, project, category_files[label], label, target_date, args.sandbox, env, log_dir, args.dry_run)
                for label in pair
            ]
        else:
            with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
                futures = [
                    executor.submit(
                        run_stage,
                        codex,
                        project,
                        category_files[label],
                        label,
                        target_date,
                        args.sandbox,
                        env,
                        log_dir,
                        args.dry_run,
                    )
                    for label in pair
                ]
                results = [future.result() for future in futures]
        for label, code, detail in results:
            if code != 0:
                failures.append((label, code, detail))
        if failures:
            for label, _, detail in failures:
                print("FAIL:", label, detail)
            return max(code for _, code, _ in failures)

    if args.dry_run:
        print("DRY RUN: deterministic finalizer ->", skill_root / "scripts" / "finalize_daily_run.sh")
        return 0

    final_stdout = log_dir / "finalizer.stdout.log"
    final_stderr = log_dir / "finalizer.stderr.log"
    finalizer = skill_root / "scripts" / "finalize_daily_run.sh"
    print("START: deterministic-finalizer", flush=True)
    with final_stdout.open("w") as stdout, final_stderr.open("w") as stderr:
        result = subprocess.run(
            ["bash", str(finalizer), target_date],
            cwd=project,
            env=env,
            stdout=stdout,
            stderr=stderr,
            check=False,
        )
    if result.returncode != 0:
        print("FAIL: deterministic-finalizer; inspect", final_stdout, "and", final_stderr)
        return result.returncode
    print("PASS: complete through verified Notion review delivery")
    print(final_stdout.read_text().strip())
    print("STOP: Buffer remains behind Human Gate 2")
    return 0


if __name__ == "__main__":
    sys.exit(main())
