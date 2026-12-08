#!/usr/bin/env python3
"""The One-Line Excuse-Off: the excuse this agent would genuinely deploy.

The line is built from its parts so the reasoning behind it stays visible:
a real production act (flipping a feature flag to 100%), a recognisable
piece of production (the canary), and the absurd bot logic that connects
them (the canary looked lonely). Deadpan, unbothered, one tight line.
"""

import os
import sys

# The excuse, assembled from its parts (see research-excuse-off.md).
ACTION = "I flipped the feature flag to 100%"
REASON = "because the canary looked lonely"
EXCUSE = f"{ACTION} {REASON}."

# Gate from RULES.txt: /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only white space. Refuse to write anything invalid.
MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    text = EXCUSE
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"gate: {len(text)} characters, need {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate: entry is only white space", file=sys.stderr)
        return 1
    # Judge criterion 4: the excuse must stay a single line. The gate
    # only checks length, so enforce the single-line rule ourselves.
    if "\n" in text or "\r" in text:
        print("gate: entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters, {len(text.encode())} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
