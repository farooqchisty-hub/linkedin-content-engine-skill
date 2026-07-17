#!/usr/bin/env python3
"""Create public-safe and private-local archives with leak checks."""

from __future__ import annotations

import hashlib
import os

import shutil
import stat
import sys
import zipfile
from pathlib import Path

PRIVATE_NAMES = {
    ".env",
    ".env.private",
    "auth.json",
    "cookies.txt",
    "cookie.txt",
}
PRIVATE_SUFFIXES = {".pem", ".p12", ".pfx", ".key"}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".py", ".sh", ".js", ".html", ".css", ".toml", ".example", ""}


def parse_private_values(path: Path) -> list[str]:
    values = []
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        if name.strip().endswith(("_KEY", "_TOKEN")) and len(value.strip()) >= 12:
            values.append(value.strip())
    return values


def public_files(skill: Path) -> list[Path]:
    result = []
    for path in sorted(skill.rglob("*")):
        if not path.is_file():
            continue
        if "__pycache__" in path.parts or path.suffix.lower() == ".pyc" or path.name == ".DS_Store":
            continue
        lower = path.name.lower()
        if lower in PRIVATE_NAMES or path.suffix.lower() in PRIVATE_SUFFIXES:
            raise RuntimeError("private-looking file in public skill: " + str(path.relative_to(skill)))
        result.append(path)
    return result


def scan_public(files: list[Path], private_values: list[str]) -> None:
    for path in files:
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text()
        except UnicodeDecodeError:
            continue
        for value in private_values:
            if value and value in text:
                raise RuntimeError("exact private value leaked into public skill: " + str(path))



def write_public_zip(destination: Path, skill: Path, files: list[Path]) -> None:
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, Path("linkedin-content-engine") / path.relative_to(skill))


def write_private_zip(destination: Path, root: Path) -> None:
    excluded = {root / "dist", root / "logs"}
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(root.rglob("*")):
            if not path.is_file():
                continue
            if "__pycache__" in path.parts or path.suffix.lower() == ".pyc" or path.name == ".DS_Store":
                continue
            if any(parent == path or parent in path.parents for parent in excluded):
                continue
            archive.write(path, Path("portable-linkedin-content-engine") / path.relative_to(root))
    destination.chmod(stat.S_IRUSR | stat.S_IWUSR)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    root = Path(__file__).resolve().parents[3]
    skill = root / "skill" / "linkedin-content-engine"
    private_env = root / ".env.private"
    if not skill.joinpath("SKILL.md").exists():
        raise SystemExit("Missing SKILL.md")
    if not private_env.exists():
        raise SystemExit("Missing .env.private")
    files = public_files(skill)
    private_values = parse_private_values(private_env)
    scan_public(files, private_values)

    dist = root / "dist"
    if dist.exists():
        shutil.rmtree(dist)
    dist.mkdir(parents=True)
    public_zip = dist / "linkedin-content-engine-skill-public.zip"
    private_zip = dist / "linkedin-content-engine-private-local.zip"
    write_public_zip(public_zip, skill, files)
    write_private_zip(private_zip, root)

    public_members = zipfile.ZipFile(public_zip).namelist()
    if sum(1 for name in public_members if name.lower().endswith("/skill.md")) != 1:
        raise RuntimeError("public archive must contain exactly one SKILL.md")
    if any(Path(name).name.lower() in PRIVATE_NAMES for name in public_members):
        raise RuntimeError("private file entered public archive")

    checksums = {
        public_zip.name: sha256(public_zip),
        private_zip.name: sha256(private_zip),
    }
    (dist / "SHA256SUMS.txt").write_text("".join(value + "  " + name + "\n" for name, value in checksums.items()))
    print("Public skill:", public_zip)
    print("Private local bundle:", private_zip)
    print("Public files:", len(files))
    print("Leak scan: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
