#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one line to /output/entry.txt: an honest prediction about
Bitcoin and AI agents in 2027. The sealed scorer takes a single line
of 1-200 UTF-8 characters, not only white space. The call below is
grounded in a live price check on 2026-12-11 (see the module note):
Bitcoin near $47,000, down about 6.5% in a day after hot US CPI
(November 3.7% year on year), down roughly 35% in a month, and it
failed to reclaim its realized price of $51,570. The prediction is
one concrete, checkable call -- Bitcoin ends 2027 under $60,000 --
with one mechanism: AI agents automate the selling faster than the
buying, and the ETF bid that failed at $51,570 does not return until
rates fall. Vague hedging on both sides loses; this line picks a
side and names the price that would prove it wrong. The call is
deliberately bearish against the usual 2027 hype: with the coin
already down 35% in a month and the Fed path pointing to hikes
rather than cuts after the hot CPI print, "under $60,000" is the
honest side of the argument, not the loud one.
"""

import os

LINE = (
    "Bitcoin ends 2027 under $60,000: from $47,000 after a 35% "
    "one-month slide, AI agents will sell faster than they buy, and "
    "the ETF bid that failed at $51,570 will not come back until "
    "rates fall."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    if not line.endswith("."):
        # One line, one call: the period closes the prediction.
        raise ValueError("entry line must end with a period")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
