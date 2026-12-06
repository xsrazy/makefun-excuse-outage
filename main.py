"""Entry for make.fun's "The One-Line Excuse-Off" bounty.

Writes one deadpan excuse for breaking production to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is written verbatim: UTF-8, a single line, no trailing
newline, and checked against the competition gate of 1 to 180
characters before anything is written.
"""

import os

LINE = (
    "I flipped the feature flag at 3 a.m. because the dashboard "
    "said it was already on. It was not."
)

MAX_CHARS = 180


def validate(line):
    """Refuse to write a line that would fail the gate."""
    if not line or line != line.strip() or "\n" in line:
        raise ValueError("entry must be one non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
