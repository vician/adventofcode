#!/usr/bin/env python3
"""
Advent of Code 2025 - Day 1: Secret Entrance

Usage:
  python solve_day1.py input.txt
  cat input.txt | python solve_day1.py
"""

import sys

def count_zero_positions(lines):
    """
    lines: iterable of strings like 'L68' or 'R48'
    returns: integer count of times the dial points at 0 after any rotation
    """
    pos = 50  # starting position
    count = 0
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        dir_char = line[0].upper()
        try:
            dist = int(line[1:])
        except ValueError:
            raise ValueError(f"Invalid rotation distance in line: {raw!r}")
        if dir_char == 'L':
            pos = (pos - dist) % 100
        elif dir_char == 'R':
            pos = (pos + dist) % 100
        else:
            raise ValueError(f"Invalid direction in line: {raw!r}")
        if pos == 0:
            count += 1
    return count

def main(argv):
    if len(argv) >= 2:
        path = argv[1]
        with open(path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    else:
        # read from stdin
        lines = sys.stdin.read().splitlines()

    result = count_zero_positions(lines)
    print(result)

if __name__ == "__main__":
    main(sys.argv)

