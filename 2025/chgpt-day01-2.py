#!/usr/bin/env python3
"""
Advent of Code 2025 - Day 1: Secret Entrance (Part Two)

Counts the number of times the dial points at 0, either:
 - At the end of a rotation, or
 - At any intermediate position during the rotation (method 0x434C49434B)
"""

import sys

def count_zero_positions_method_434C49434B(lines):
    pos = 50  # starting position
    count = 0

    for raw in lines:
        line = raw.strip()
        if not line:
            continue

        d = line[0]
        dist = int(line[1:])

        # Determine signed step
        step = dist if d == 'R' else -dist

        # Count how many times we pass 0 during movement.
        # Movement is linear on an infinite number line, then taken mod 100.
        old = pos
        new = (pos + step) % 100

        # How many complete 100-step loops?
        loops = abs(step) // 100
        count += loops  # each full loop hits 0 once

        # Now check the partial remainder movement (the steps that don't complete a loop)
        rem = abs(step) % 100
        direction = 1 if step > 0 else -1

        # Simulate the path on the infinite line: old → old + step.
        # 0 on the circle corresponds to any integer congruent to 0 mod 100: ..., -100, 0, 100, ...
        # We want to know if the open interval between old and old+direction*rem crosses one of these.
        start = old
        end = old + direction * rem

        if direction > 0:
            # moving positive: cross 0 mod 100 if we cross a multiple of 100
            # nearest multiple of 100 >= start
            m = ((start + 99) // 100) * 100
            if m <= end:
                count += 1
        else:
            # moving negative: cross a multiple of 100 if m is in [end, start]
            m = (start // 100) * 100
            if m >= end:
                count += 1

        # Now move the dial
        pos = new

        # Count landing exactly on 0
        if pos == 0:
            count += 1

    return count


def main(argv):
    if len(argv) >= 2:
        with open(argv[1], "r", encoding="utf-8") as f:
            lines = f.readlines()
    else:
        lines = sys.stdin.read().splitlines()

    print(count_zero_positions_method_434C49434B(lines))


if __name__ == "__main__":
    main(sys.argv)

