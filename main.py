# One-line deadline excuse, written to /output/entry.txt.
# The excuse is assembled from four short fragments, so the
# finished line reads like something a real person would say.

import pathlib

FRAGMENTS = (
    "I was on time until",
    "my cat sat on the keyboard",
    "and submitted a blank file",
    "with great confidence.",
)


def build_excuse():
    return " ".join(FRAGMENTS)


def write_excuse():
    line = build_excuse() + "\n"
    if not 1 <= len(line) <= 120:
        raise ValueError("excuse is outside the 120-character gate")
    target = pathlib.Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")


write_excuse()
