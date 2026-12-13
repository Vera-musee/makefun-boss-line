#!/usr/bin/env python3
"""Write the one-line entry to $OUTPUT_DIR/entry.txt (default /output)."""
import os
import sys
from pathlib import Path

LINE = "Per my last email — sent at 2 a.m. to myself, titled 'resign' — I'd like to finally cc you on it, right after this meeting about the meeting."
MAX_CHARS = 200


def main() -> int:
    if "\n" in LINE or LINE != LINE.strip():
        print("entry must be a single trimmed line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"entry too long: {len(LINE)} > {MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
