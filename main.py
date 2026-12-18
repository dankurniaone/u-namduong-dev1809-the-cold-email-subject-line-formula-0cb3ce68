"""Cold-email subject line formula entry.

The mechanism is proof before pitch: the sender has already made a short
artifact for this recipient, and the subject line names one specific leak
the artifact shows. A busy stranger opens because the work is done, the
time cost is stated, and the leak is about their own business.
"""

import os
from pathlib import Path

FORMULA = "Made [Company] a [minutes]-min [artifact]: [specific leak]"
EXAMPLE = (
    "Made Brightpath Dental a 2-min screen recording: "
    "your booking page closes at 6pm"
)

ENTRY = f"Formula: {FORMULA}\nExample: {EXAMPLE}\n"


def candidate_dirs():
    """Yield output folders in the order the grader may provide them."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir)
    yield Path("/output")
    yield Path("./output")


def write_entry():
    """Write entry.txt to the first candidate folder that accepts it."""
    errors = []
    for folder in candidate_dirs():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(ENTRY, encoding="utf-8")
            return target
        except OSError as exc:
            errors.append(f"{folder}: {exc}")
    raise RuntimeError("no writable output folder: " + "; ".join(errors))


def check_entry():
    """Fail loudly if the entry ever drifts past the gate limits."""
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate allows 1 to 280")
    if len(ENTRY.split()) >= 40:
        raise ValueError(f"entry is {len(ENTRY.split())} words, limit is under 40")
    for slot in ("[Company]", "[minutes]", "[artifact]", "[specific leak]"):
        if slot not in FORMULA:
            raise ValueError(f"formula lost its {slot} slot")


def main():
    check_entry()
    target = write_entry()
    print(f"wrote {target} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
