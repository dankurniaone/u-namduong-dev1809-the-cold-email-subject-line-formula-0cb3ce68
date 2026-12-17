import os

ENTRY = (
    "Formula: Your [page A] says [promise]; your [page B] says "
    "[contradiction]: fix inside\n"
    "Example: Your homepage says ships in 24 hours; your checkout "
    "says delivery takes 5 days: fix inside"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
