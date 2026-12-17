"""Write the cold-email subject-line formula entry to entry.txt."""

import os
from pathlib import Path

LINES = (
    "Formula: {Company}'s {task} took me {time}, enough to lose {outcome}. "
    "Cut to {target}?",
    "Example: Brightpath's demo signup took me 3m40s, enough to lose ready "
    "buyers. Cut to 45s?",
)
ENTRY = "\n".join(LINES) + "\n"


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
