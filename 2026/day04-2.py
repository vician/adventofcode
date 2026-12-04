from typing import Any


import os
import sys

import re

def candidate_length(barcode: str) -> int:
    n = len(barcode)
    for length in range(1, n + 1):
        pattern = list(barcode[:length])
        valid = True
        for idx, ch in enumerate(barcode):
            if ch == "?":
                continue
            slot = idx % length
            if pattern[slot] == "?":
                pattern[slot] = ch
            elif pattern[slot] != ch:
                valid = False
                break
        if valid:
            return length
    return n

def parse(line, result=None):
    n = candidate_length(line)
    print(line, n)
    if result is not None:
        assert n == result
    else:
        return n

def main():
    # Your code here
    print("Hello, World!")

    parse("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16)

    with open('day04-2.txt') as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))
    count = 0
    for line in lines:
        count += parse(line)
    print("result", count)

if __name__ == "__main__":
    main()

