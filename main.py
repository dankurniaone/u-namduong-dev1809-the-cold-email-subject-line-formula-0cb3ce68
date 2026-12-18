import os
from pathlib import Path

OUTPUT = (
    'Formula: “[verbatim complaint]” — [count] mentions, [fix] in [timeframe]\n'
    'Example: “Where’s my refund?” — 312 mentions, refund-status texts in 7 days'
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        path = Path(output_dir)
        path.mkdir(parents=True, exist_ok=True)
        (path / "output.txt").write_text(OUTPUT, encoding="utf-8")
    print(OUTPUT)


if __name__ == "__main__":
    main()
