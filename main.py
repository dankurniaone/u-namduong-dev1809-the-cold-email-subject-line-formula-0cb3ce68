import os

ENTRY = """The Earned Delete

Formula: close this if [one metric a single person owns] already beats [a real top-quartile benchmark]

Example: close this if trial-to-paid already beats 18%

Why it opens: the exit comes first, so the guard drops. Then the benchmark makes them check their own number. Beat it and they reply to prove it. Miss it and they need to know why 18.

Rule: one metric, one owner, eight words or fewer, a benchmark you can source. No benchmark, no send. Line one of the body pays it off: say where the number came from, then offer one fix.
"""


def write_to(path):
    os.makedirs(path, exist_ok=True)
    with open(os.path.join(path, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append("./output")
    for target in targets:
        try:
            write_to(target)
        except Exception:
            pass


if __name__ == "__main__":
    main()
