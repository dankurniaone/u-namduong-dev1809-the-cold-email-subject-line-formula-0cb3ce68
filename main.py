"""Write the cold-email subject line entry.

The formula names a rival's recent move and asks whether the
recipient wants to match it by a set day. Five slots, all things
a sender can check before sending: the person's name, the rival,
what the rival did, the recipient's company, and the day.
"""

import os

FORMULA = "[Name], [rival] just [move] - match it at [company] by [day]?"
EXAMPLE = (
    "Maya, Loopwork just cut onboarding from 9 days to 2 "
    "- match it at Brightpath by Friday?"
)

ENTRY = "Formula: " + FORMULA + "\nExample: " + EXAMPLE + "\n"

# The brief caps the entry at 40 words and the gate at 280 characters.
assert len(ENTRY.split()) < 40, len(ENTRY.split())
assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def output_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(".", "output", "entry.txt"))
    return paths


def write_entry():
    written = []
    for path in output_paths():
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            written.append(path)
        except OSError:
            continue
    return written


if __name__ == "__main__":
    done = write_entry()
    if not done:
        raise SystemExit("could not write entry.txt anywhere")
    print("wrote " + ", ".join(done))
