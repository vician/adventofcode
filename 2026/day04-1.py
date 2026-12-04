from typing import Any


import os
import sys

import re


#def tokens_for_prefix(s: str, k: int) -> list[str]:
#    # Represent each of the first k characters as a single regex atom
#    return ["[roygbv]" if ch == "?" else ch for ch in s[:k]]
#
#
#def candidate_length(s: str) -> int:
#    n = len(s)
#    for k in range(1, n + 1):
#        unit = tokens_for_prefix(s, k)
#        full_reps, tail_len = divmod(n, k)
#        regex_str = "^" + ("".join(unit) * full_reps) + ("".join(unit[:tail_len])) + "$"
#        if re.fullmatch(regex_str, s):
#            return k
#    return n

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

    parse("rgbrgbrgbr", 3)
    parse("?rv", 2)
    parse("o??v???y", 5)
    parse("??bg?v??", 4)
    parse("??b?????", 1)
    parse("???", 1)

    with open('day04-1.txt') as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))
    count = 0
    for line in lines:
        count += parse(line)
    print("result", count)

if __name__ == "__main__":
    main()

