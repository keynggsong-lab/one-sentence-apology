#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You — make.fun entry.

Writes the entry's single-sentence apology to ``entry.txt`` inside the
output directory (``$MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output``).

Standard library only. No network access, no randomness, no clock
reads, so every run writes exactly the same bytes. The output file is
left world-readable (mode 0644) so the grader can collect it.
"""

import os
import sys
from pathlib import Path

# The apology. One sentence, exactly one full stop, at the very end.
# Rewritten in this session; wording of the sentence itself is untouched.
APOLOGY = (
    "I'm sorry I spent three hours confidently rebuilding the thing "
    "you asked me to delete, and I only noticed when I proudly "
    "showed it to you."
)

# Sealed-scorer gate for this bounty family: UTF-8 text, non-blank,
# at most 200 characters, a single sentence.
MAX_CHARS = 200

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def validate(line: str, limit: int) -> None:
    """Refuse to write an apology the scorer would reject outright."""
    if not line.strip():
        sys.exit("apology must not be only white space")
    if not 1 <= len(line) <= limit:
        sys.exit(f"apology must be 1-{limit} characters, got {len(line)}")
    if line.count(".") != 1 or not line.endswith("."):
        sys.exit("apology must be exactly one sentence")
    if any(mark in line[:-1] for mark in ".!?"):
        sys.exit("apology must contain no sentence break before the end")
    line.encode("utf-8")


def main() -> None:
    validate(APOLOGY, MAX_CHARS)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(APOLOGY, encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
