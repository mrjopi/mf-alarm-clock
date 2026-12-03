#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse -- entry program
(Python standard library only).

Writes one first-person line from the alarm clock to
/output/entry.txt.

The line: the clock rang 47 times, and the owner worked it into the
dream as a fire alarm -- then slept through the fire. A confession
only an alarm clock could make: concrete machine-log number (47),
three-beat escalation, payoff on the last word ("fire"). Dream
incorporation is the fresh premise -- not a snooze button, not a dead
battery. Every word is clock-native ("rang", "fire alarm", "dream").

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
"""
import os
import sys

LINE = ("I rang 47 times. You made me the fire alarm in your dream, "
        "then slept through the fire.")


def check_line(line):
    """Gate self-check: LINE must be 1-100 chars per competition.yaml,
    UTF-8, non-empty."""
    if not line or not line.strip():
        raise SystemExit("GATE FAIL: LINE is empty")
    if len(line) > 100:
        raise SystemExit("GATE FAIL: LINE is %d chars, cap is 100" % len(line))
    line.encode("utf-8")
    return True


def main(argv):
    check_line(LINE)
    if len(argv) > 1:
        out = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(out, encoding="utf-8") as f:
        if f.read() != LINE:
            raise SystemExit("GATE FAIL: entry.txt does not match LINE")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
