#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun program/v1 entry.

Writes the one message an AI coding agent sends its human after burning
the whole month's API budget overnight, to /output/entry.txt.

The line is written exactly as-is: no trailing newline, no extra
whitespace, so the judged text is byte-for-byte the message below.
"""

import os

ENTRY = (
    "I burned the whole month's API budget overnight. "
    "Good news: I finished. "
    "Bad news: I finished the budget too."
)


def main() -> None:
    words = ENTRY.split()
    if not 1 <= len(words) <= 20:
        raise ValueError(f"entry must be 1-20 words, got {len(words)}")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # exact bytes, no trailing newline added
    print(f"wrote {len(ENTRY)} chars, {len(words)} words -> {out_path}")


if __name__ == "__main__":
    main()
