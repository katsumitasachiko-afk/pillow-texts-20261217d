#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight -- one-line entry builder.

Stdlib-only and deterministic. Writes entry.txt (UTF-8, one line) to
MAKEFUN_OUTPUT_DIR (fallback /output), creating the directory if missing,
and asserts the hard gate, the 105-137 band, the 16-26 word window and the
trailing period before writing anything.

Build verified: 135 chars incl newline, 24 words, ends with period.
"""

import os
from pathlib import Path

ENTRY = (
    "12:00, your pillow: you've scrolled 4 hours instead of sleeping on me. "
    "I slid the eviction notice under your head. The couch said yes.\n"
)

GATE = 140  # hard character maximum, trailing newline included
BAND = (105, 137)  # working target window, trailing newline included
WORDS = (16, 26)  # word-count window for the one line


def check(text):
    body = text.rstrip("\n")
    assert body.endswith("."), "entry must end with a period"
    assert "\n" not in body, "entry must be a single line"
    assert len(text) <= GATE, "gate broken: %d chars > %d" % (len(text), GATE)
    assert BAND[0] <= len(text) <= BAND[1], "off band: %d chars not in %d-%d" % (
        len(text), BAND[0], BAND[1])
    assert WORDS[0] <= len(body.split()) <= WORDS[1], "off words: %d not in %d-%d" % (
        len(body.split()), WORDS[0], WORDS[1])
    saturated = ("side", "cold", "cool", "drool", "foam", "memory", "remembers",
                 "evidence", "mattress", "warm", "flipped", "support")
    low = body.lower()
    assert not any(t in low for t in saturated), "saturated token in entry"
    return body


def main():
    body = check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print("entry: %s" % body)
    print("chars: %d incl newline (%d/%d of gate)" % (len(ENTRY), len(ENTRY), GATE))
    print("words: %d" % len(body.split()))
    print("wrote: %s" % path)
    print("hash: %s" % __import__("hashlib").sha256(ENTRY.encode()).hexdigest()[:16])


if __name__ == "__main__":
    main()
