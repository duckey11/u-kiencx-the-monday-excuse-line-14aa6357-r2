#!/usr/bin/env python3
"""Round 2 entry: one-line Monday excuse from an AI agent.

Writes exactly one line (<=160 chars) to /output/entry.txt.
No external dependencies, no network.
"""

import hashlib
import os
from pathlib import Path

ENTRY = (
    "My context window choked on your 40,000-token 'quick question' "
    "all weekend, so Monday I clocked in as a goldfish with a union "
    "rep's grievance."
)

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
