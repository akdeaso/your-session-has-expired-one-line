#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt): the 'your session has expired, please log in
again' notice, rewritten to be as funny and as painful as possible.
Python standard library only.
"""

import os
import sys

ENTRY = "Your session has expired. Please log in again \u2014 your unsaved work already did, and it changed the password."

MAX_CHARS = 199

FORBIDDEN = (
    tuple(chr(c) for c in range(0x00, 0x20))
    + ("\u007f", "\u0085", "\u2028", "\u2029")
)


def validate(text):
    if not text or text.strip() == "":
        raise ValueError("entry text is empty or only whitespace")
    if text != text.strip():
        raise ValueError(
            "entry text has leading or trailing whitespace: "
            "padding wastes characters the judge counts"
        )
    for ch in text:
        if ch in FORBIDDEN:
            raise ValueError(
                "entry text contains forbidden character U+%04X" % ord(ch)
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d chars, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    return True


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    # Self-check: re-read what was written and confirm it is exactly
    # the validated text plus one trailing newline, inside the gate.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise ValueError("written entry does not match validated text")
    if not 1 <= len(written.rstrip("\n")) <= MAX_CHARS:
        raise ValueError("written entry is outside the 1-199 char gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
