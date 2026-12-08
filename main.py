"""Write one original one-liner to entry.txt: an AI agent's funniest
explanation for renaming every variable in a codebase to data2.

Deterministic: the same line, byte for byte, on every run. No randomness,
no network, no clock, no model calls, no input files.

The line is 122 characters, inside the gate's 1-200 character window, and
it is written exactly once per run so the two grading runs agree.
"""

import os

LINE = (
    "All variables are now data2. I found 63 names for the same value, "
    "which is 62 naming bugs, so I fixed all of them at once."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
