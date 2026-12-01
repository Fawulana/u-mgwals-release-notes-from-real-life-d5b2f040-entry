#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Deterministic, offline, stdlib-only. Writes a single changelog line
(<= 160 characters) to /output/entry.txt, byte-identical on every run.
"""

import os

# The line: a flat release-note entry for the everyday bug of never
# actually getting up when the alarm goes off. Concrete numbers
# (05:30 / 09:12), changelog vocabulary (v2.0.1, BUG-4417, WONTFIX),
# and the punch lands last.
LINE = (
    "v2.0.1 [BUG-4417]: Alarm dismissed at 05:30; user resurfaced "
    "at 09:12. Snooze button promoted to core feature; waking up "
    "marked WONTFIX."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, must be 1-160"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
