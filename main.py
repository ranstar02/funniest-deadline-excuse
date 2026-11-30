#!/usr/bin/env python3
"""Print the funniest deadline excuse."""
import os

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "excuse.txt"), encoding="utf-8") as f:
        print(f.read().strip())

if __name__ == "__main__":
    main()
