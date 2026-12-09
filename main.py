#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — Luis's entry.

Writes one line (<=140 characters) to /output/entry.txt.

Angle (Mode 12): the line was said in the WRONG ROOM. The speaker opened
the wrong door and a rallying line meant for friends landed in front of
the whole board instead. The context sentence carries the wrong door and
who was there; the quoted line carries the regret — asking the board
itself who else is quitting.
"""
import os

LINE = 'Wrong door \u2014 the whole board turned as I announced: "Right, who else is quitting with me?"'


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    # Per-part validation: context sentence and quoted line checked separately.
    context, quoted = LINE.split(': "', 1)
    assert context, "context sentence before ': \"' is empty"
    assert quoted, "quoted line after ': \"' is empty"
    assert 1 <= len(context) <= 140, f"context is {len(context)} chars, must be 1-140"
    assert 1 <= len(quoted) <= 140, f"quoted line is {len(quoted)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
