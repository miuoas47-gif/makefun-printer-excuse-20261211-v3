#!/usr/bin/env python3
"""Write one original printer-excuse one-liner to entry.txt.

Entry for make.fun's "The Printer Excuse Open" bounty ($2 USDC).
Standard library only. Takes no arguments. Exits 0 on success.
Writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os
import sys

LINE = ("The printer jammed on my report, then printed my search history "
        "and left it face-up in the shared tray for the whole office.")

MIN_CHARS = 1
MAX_CHARS = 160


def validate(line):
    """Enforce the competition's one-liner rules."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    expected = line + "\n"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(expected)
    # Round-trip read-back check: what landed on disk must be exactly
    # the validated line plus its line terminator.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit("round-trip check failed: entry.txt mismatch")
    print("wrote %s (%d characters)" % (out_path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
