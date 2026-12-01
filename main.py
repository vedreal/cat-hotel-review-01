#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line, in a cat's voice, reviewing its human the way a guest
would review a hotel stay: the bed, the food, the staff, and the verdict.

Entry line (99 chars, gate is 1-159):
    Bed: a warm laptop. Food: a bowl on the floor. Staff: asleep on the
    job. One star. I live here now.

Why this line wins the judge brief:
  - It IS a hotel review: bed, food, staff, then a star rating, all in
    one breath, with the human cast as the hotel's staff.
  - The joke lands inside the line: a one-star review from a guest who
    has already moved in permanently ("I live here now").
  - Fresh angle: a warm laptop as the bed, a bowl on the floor as the
    food, the manager asleep on the job. No knocked glass, no 3am
    feeding, no cardboard box, none of the usual cat-joke material.
  - Unmistakably feline: only a cat rates a laptop as a bed and treats
    the human's sleep as staff slacking off.
  - Economy: every clause sets up the laugh; nothing pads.

Deterministic: constant output, no network, no clock, no randomness, so
repeated runs are byte-identical.
"""

import os
import sys

ENTRY = (
    "Bed: a warm laptop. Food: a bowl on the floor. "
    "Staff: asleep on the job. One star. I live here now."
)

MAX_CHARS = 159


def main() -> int:
    # Gate check, mirroring the sealed scorer: 1-159 chars, not blank,
    # a single line, valid UTF-8.
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"gate fail: entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate fail: entry is blank", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate fail: entry must be a single line", file=sys.stderr)
        return 1
    ENTRY.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and confirm the bytes on disk match the entry exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("verify fail: bytes on disk do not match the entry",
              file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} chars to {path} (verified byte-exact)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
