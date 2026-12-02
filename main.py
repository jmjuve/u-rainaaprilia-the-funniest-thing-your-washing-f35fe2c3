"""The Funniest Thing Your Washing Machine Would Say.

Writes one short first-person line in a washing machine's voice to
entry.txt (1 to 280 characters, a single line, no trailing newline).
"""

import os

ENTRY = "I counted every sock you loaded, spun them at 1,400 RPM, and still found your dignity in the lint trap \u2014 I'm keeping it as evidence."

MAX_CHARS = 280


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters, got {len(ENTRY)}")
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back check failed: entry.txt does not match ENTRY")
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
