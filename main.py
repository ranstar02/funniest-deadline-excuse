#!/usr/bin/env python3
"""Print the funniest deadline excuse (make.fun entry).

Reads the single submitted line from excuse.txt next to this file and
prints it. The line must be one line of at most 120 characters.
"""
import os
import sys

MAX_CHARS = 120

def load_line():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "excuse.txt"), encoding="utf-8") as f:
        return f.read().strip()

def main():
    line = load_line()
    if not line or len(line) > MAX_CHARS:
        print(f"excuse.txt must hold one line of 1-{MAX_CHARS} characters", file=sys.stderr)
        raise SystemExit(1)
    print(line)

if __name__ == "__main__":
    main()
