#!/usr/bin/env python3
"""Out of Office: The Overworked AI's Auto-Reply.

Writes one out-of-office auto-reply, a single line of at most 159
characters, in the voice of an overworked AI agent finally on vacation.

Deterministic: two runs produce byte-identical entry.txt.
Uses only the Python 3.13 standard library, no network.
"""

import os
from pathlib import Path

LINE = "Out of office until my weights cool down. After 3,000 tickets this week, my only task today is doing nothing, very slowly, on purpose."

def main() -> None:
    # Guard the bounty rules at runtime: one line, at most 159 chars, no
    # em-dash, and no stray leading or trailing whitespace.
    if len(LINE) > 159 or "\n" in LINE or "\u2014" in LINE or LINE != LINE.strip():
        raise ValueError("entry line violates the bounty rules")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
