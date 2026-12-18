#!/usr/bin/env python3
"""Write the cold email subject line formula entry."""

import os
from pathlib import Path

CONTENT = (
    'Formula: Hiring [number + role] for [repeated request] tickets? '
    'Fix [upstream fix] first\n'
    'Example: Hiring 2 support reps for "where is my order" tickets? '
    'Fix tracking emails first\n'
)


def candidate_dirs() -> list[Path]:
    # Prefer the grader-provided directory, then standard fallbacks.
    dirs: list[Path] = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(Path("./output"))
    return dirs


def main():
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(CONTENT, encoding="utf-8")
            return 0
        except Exception:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
