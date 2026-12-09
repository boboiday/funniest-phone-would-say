#!/usr/bin/env python3
"""Write the phone's one-line confession to the bounty output path."""

from pathlib import Path

ENTRY = (
    "You text 'five minutes away' from bed, then ask me for directions. "
    "I know where you live \u2014 I am where you live."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Location services for the joke itself: keep the confession brief.
    if not 1 <= len(ENTRY) <= 200 or ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise ValueError("this handset refuses to testify in paragraphs")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
