#!/usr/bin/env python3
"""Package a skill folder into a single .skill zip.

Usage: python -m scripts.package_skill <skill-dir> [out-dir]
Run from the skill-creator directory. Exit code 0 on success.
"""
import sys
import zipfile
from pathlib import Path

from scripts.quick_validate import validate

SKIP_DIRS = {"__pycache__", ".git", "node_modules", ".venv"}
SKIP_FILES = {".DS_Store", "Thumbs.db"}


def _iter_files(root):
    for path in sorted(root.rglob("*")):
        if path.is_dir():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name in SKIP_FILES or path.suffix == ".pyc":
            continue
        yield path


def package(skill_dir, out_dir=None):
    skill_dir = Path(skill_dir).resolve()
    ok, message = validate(skill_dir)
    if not ok:
        print(f"invalid skill: {message}")
        return 1

    out_dir = Path(out_dir).resolve() if out_dir else skill_dir.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{skill_dir.name}.skill"

    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in _iter_files(skill_dir):
            archive.write(path, path.relative_to(skill_dir.parent))

    print(f"wrote {target}")
    return 0


def main(argv):
    if len(argv) not in (2, 3):
        print("usage: python -m scripts.package_skill <skill-dir> [out-dir]")
        return 2
    return package(argv[1], argv[2] if len(argv) == 3 else None)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
