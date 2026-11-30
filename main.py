"""Write the funniest deadline excuse to /output/entry.txt.

One line, at most 120 characters: a concrete, human excuse a real
person would actually say out loud.
"""

from pathlib import Path

EXCUSE = "I was on time until my cat sat on the keyboard and submitted a blank file with great confidence."

def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 120
    # characters, not only white space: a single line ending in "\n".
    text = EXCUSE + "\n"
    assert 1 <= len(text) <= 120 and text.strip(), "excuse out of gate"
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
