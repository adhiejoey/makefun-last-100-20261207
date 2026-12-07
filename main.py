#!/usr/bin/env python3
"""Validator/copier for the make.fun entry "What You'd Do With Your Last $100".

Reads the shipped entry.txt (one line, at most 280 characters), validates it
against the bounty gate, and writes it to MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3.13 standard library only — no third-party imports.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 280


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("error: entry.txt not found next to main.py", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print("error: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1

    line = text.strip()
    if not line:
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        print("error: entry contains control characters", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
