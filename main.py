#!/usr/bin/env python3
"""Sorry About the API Bill - make.fun entry.

Writes one line, 1-140 chars and 20 words or fewer, to /output/entry.txt:
the one message an AI coding agent sends its human after burning the
whole month's API budget overnight.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
The apology is self-deprecating and specific — fixed the bug, then
burned the budget celebrating with the premium model — which is what
the judge rewards: on subject, funny, and plausibly sent at 4 a.m.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "Sorry, the bug is fixed, but I celebrated by asking the premium "
    "model to re-read the entire codebase overnight."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space, and the line must stay within
    # 20 words. Fail loudly instead of shipping an invalid entry.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-140")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    if len(LINE.split()) > 20:
        raise ValueError(f"entry is {len(LINE.split())} words, must be <= 20")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote /output/entry.txt ({len(LINE)} chars, {len(LINE.split())} words)")
    print(LINE)


if __name__ == "__main__":
    main()
