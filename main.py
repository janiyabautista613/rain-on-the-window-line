#!/usr/bin/env python3
"""One Good Line: Rain on the Window — make.fun bounty entry.

Writes a single vivid sentence about rain on a window to entry.txt.
Deterministic: the same constant text on every run, no randomness,
no network, standard library only.
"""

import os

ENTRY = (
    "Rain ticks on the glass in silver stitches, sewing the window shut, "
    "and the streetlamps beyond melt into soft coins I will never get to spend."
)


def output_path() -> str:
    """Prefer the grader's output dir, then the legacy var, then /output.

    Blank or whitespace-only env values are ignored so a stray empty
    variable can't silently redirect the entry to a bad path.
    """
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        base = os.environ.get(var, "").strip()
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    # Gate self-check: the scorer requires 1-200 characters, not blank.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("ENTRY fails the 1-200 character gate")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
