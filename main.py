#!/usr/bin/env python3
"""Washing machine one-liner: the machine keeps receipts.

The drum has seen everything. It counted the socks, survived the
1,400 RPM spin, and found something in the lint trap that was never
supposed to be there. This script writes that confession to entry.txt.
"""

import os
import sys


# The machine's testimony, assembled from its own incident log.
DRUM_LOG = {
    "sock_audit": "I counted every sock you loaded",
    "spin_cycle": "spun them at 1,400 RPM",
    "lint_trap_find": "still found your dignity in the lint trap",
    "verdict": "I'm keeping it as evidence.",
}


def compose_confession(log):
    """Stitch the drum log into one first-person line."""
    # Guard: every fragment must carry real content, no blank alibis.
    fragments = {key: value.strip() for key, value in log.items()}
    missing = [key for key, value in fragments.items() if not value]
    if missing:
        raise ValueError(f"drum log missing fragments: {', '.join(missing)}")
    # Normalize any doubled spaces left by a sloppy spin cycle.
    fragments = {key: " ".join(value.split()) for key, value in fragments.items()}
    body = (
        f"{fragments['sock_audit']}, {fragments['spin_cycle']}, "
        f"and {fragments['lint_trap_find']} \u2014 {fragments['verdict']}"
    )
    return body


def resolve_output_dir():
    """Honor MAKEFUN_OUTPUT_DIR, falling back to ./out."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    return target


def main():
    line = compose_confession(DRUM_LOG)
    if not (1 <= len(line) <= 280):
        print(f"entry length {len(line)} outside 1-280", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
