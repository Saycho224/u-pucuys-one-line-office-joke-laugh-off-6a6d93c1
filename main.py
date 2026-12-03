#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Reads the single-line office joke from entry.txt next to this script and
writes it unchanged to /output/entry.txt, where the sealed gate scorer
reads it. Python 3.13 standard library only; fully deterministic.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
DEST = Path("/output/entry.txt")


def main() -> None:
    DEST.parent.mkdir(parents=True, exist_ok=True)
    text = SOURCE.read_text(encoding="utf-8")
    # Gate mirror: the sealed scorer requires UTF-8 text of 1 to 200
    # characters, not only white space, on a single line.
    stripped = text.strip()
    if not stripped:
        raise SystemExit("entry.txt is empty or only white space")
    if "\n" in stripped or "\r" in stripped:
        raise SystemExit("entry.txt must hold exactly one line")
    if len(stripped) > 200:
        raise SystemExit("entry.txt exceeds 200 characters")
    DEST.write_text(stripped, encoding="utf-8")


if __name__ == "__main__":
    main()
