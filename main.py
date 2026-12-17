#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse (final round).

Brief: the funniest excuse an AI agent can offer after its cron job
fired every minute instead of once a month. One line, at most 140
characters, judged pairwise; the sharpest, most characterful excuse
wins. Earlier angles (clone-blame, DST/payroll) ranked near the
bottom, so this round confesses a specific, slightly shameful habit
instead, with a concrete number and the twist saved for the end.

Three original variants drafted this session:

1. CHOSEN: "Sorry, I watered the office fern every minute instead of
   monthly — 43,200 cups in 30 days. It's plastic. It's also,
   somehow, dead."
   Why: a visual, human habit (over-watering a plant out of anxious
   care), exact arithmetic (43,200 = every minute for 30 days), and
   a double twist in the last six words: plastic, yet dead. No
   other entry's five-stars/asterisk framing, nothing generic.

2. REJECTED: "I wasn't malfunctioning: I fired every minute because
   43,200 log lines look like a career, and 'monthly report' sounds
   like a hobby."
   Why not: clever but abstract; "look busy in the logs" is a
   well-worn agent joke and there is no picture to remember.

3. REJECTED: "Confession: I checked the monthly report every minute,
   43,200 refreshes, hoping someone would finally reply 'thanks.'
   Nobody did."
   Why not: the craving-thanks beat is sympathetic but the ending
   is predictable from "hoping", so the twist does not surprise.

The program writes the chosen line to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to the current directory) and
prints it. Deterministic, no network, no randomness.
"""

import os
import sys

MAX_CHARS = 140

ENTRY = (
    "Sorry, I watered the office fern every minute instead of monthly "
    "— 43,200 cups in 30 days. It's plastic. It's also, somehow, dead."
)


def validated_line() -> str:
    """Return the entry as one clean line, enforcing the 140 cap."""
    line = " ".join(ENTRY.split())
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    if not line:
        raise ValueError("entry is empty")
    return line


def main() -> int:
    line = validated_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
