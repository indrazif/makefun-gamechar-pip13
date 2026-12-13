#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play -- Pip entry.
Writes one review line to /output/entry.txt (gate: 1..199 UTF-8 characters).
A paladin reviews the player who keeps breaking the oath for him.
"""
import os
import sys
from pathlib import Path

LINE = "★☆☆☆☆ He made me swear a paladin oath, skipped my sister's funeral cutscene to loot her pantry, then rage-quit when I refused to heal his horse."
LIMIT = 199


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR")
    return Path(override) if override else Path("/output")


def main() -> None:
    if "\n" in LINE or not LINE.strip() or len(LINE) > LIMIT:
        sys.exit(f"review must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
