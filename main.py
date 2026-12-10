#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one horror story for developers (a single sentence, <= 200 chars)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set, for local runs).
"""

import os
from pathlib import Path

STORY = (
    "I ran rm -rf in the wrong terminal, watched our entire production "
    "database vanish in seconds, and realized the backup I'd bet my job on "
    "had been failing silently for six months."
)


def main() -> None:
    story = STORY.strip()
    assert 1 <= len(story) <= 200, f"story is {len(story)} chars, must be 1-200"
    assert story.count(".") == 1 and story.endswith("."), "must be one sentence"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(story, encoding="utf-8")
    print(f"Wrote {len(story)} chars to {out_path}")


if __name__ == "__main__":
    main()
