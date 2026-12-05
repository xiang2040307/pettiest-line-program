#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line (<=140 chars) about the pettiest thing a piece of
software has ever done to a person, to /output/entry.txt.
"""

import os
import stat

ENTRY = (
    "My calendar reminded me of the meeting I'd missed, "
    "at the exact minute it ended, with a cheerful 'Hope it went well!'"
)
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    line = ENTRY.strip()
    assert line, "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 140, f"entry is {len(line)} chars, over the 140 cap"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, expected 0644"
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == line, "read-back mismatch"
    assert not back.endswith("\n"), "entry.txt must have no trailing newline"
    assert len(back.encode("utf-8")) == len(line.encode("utf-8")), "byte length mismatch"
    print(f"wrote {len(line)} chars / {len(line.encode('utf-8'))} bytes to {OUT_PATH}")


if __name__ == "__main__":
    main()
