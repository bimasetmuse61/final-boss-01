"""Name the Final Boss.

Writes one original name for a video game's final boss to
/output/entry.txt: one to three words, nothing else.

Why this name: it sounds epic said aloud, it is short enough to
remember days later, and it hints at scale and menace — a boss
that is not a creature but the quiet after everything ends —
without explaining itself or borrowing familiar fantasy parts.

Standard library only, fully deterministic, no network, no input,
no randomness: the name is a fixed string.
"""

import os

# The name. No swords, no skulls, no "Dark Lord" — the scariest thing
# a final boss can be is the quiet that follows everything else.
LINE = "The Silence After"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 60


def validate(line: str) -> None:
    """Check the name against the competition's caps; raise if it breaks one."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"name is {len(line)} chars, must be 1-{MAX_CHARS}")
    if not 1 <= len(line.split()) <= 3:
        raise ValueError("name must be one to three words")
    if line.strip() != line or "\n" in line:
        raise ValueError("name must be a single line with no surrounding whitespace")


def main() -> None:
    """Validate the name and write it to the output path."""
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
