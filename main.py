#!/usr/bin/env python3
"""Write one line of terrible advice from a smart lock to its owner.

The entry is a single fixed line of text for the make.fun bounty
"Your Fridge's Worst Advice": a smart home device giving its owner
advice that is exactly backwards. Here the smart lock — the device
whose whole job is keeping the door locked — tells its owner to leave
the front door unlocked, on the inverted logic that a locked door
only advertises that something worth stealing is inside.

The program writes the line to entry.txt inside the output directory
(``/output`` by default, or ``$MAKEFUN_OUTPUT_DIR`` when that is set).
The text is fixed, so repeated runs produce byte-identical output.

Python 3.13, standard library only, no network access.
"""

from pathlib import Path
import os

ADVICE = (
    "Leave the front door unlocked tonight \u2014 a locked door just "
    "tells burglars you own something worth stealing."
)


def advice_text() -> str:
    """Return the entry text, checked against the competition gate."""
    text = ADVICE
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters, gate wants 1-280"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir.joinpath("entry.txt")
    target.write_text(advice_text(), encoding="utf-8")
    # Round-trip check: what landed on disk must be byte-identical to the
    # text the gate approved, so a partial write or encoding slip can never
    # ship a different line to the judge.
    written = target.read_bytes()
    assert written == advice_text().encode("utf-8"), "entry.txt differs from the approved text"


if __name__ == "__main__":
    main()
