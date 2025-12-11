#!/usr/bin/python3

import os
from pprint import pp
import sys
from functools import lru_cache

routes = {}

@lru_cache(None)
def recursion(key, fin):
    # print(key)
    if key == "out":
        return 0
    if key not in routes:
        print("ERROR: Not found!")
        sys.exit(1)
    total = 0
    for next in routes[key]:
        if next == fin:
            total += 1
        else:
            total += recursion(next, fin)
    return total

def main():
    # Your code here
    print("Hello, World!")
    file = 'day11-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day11-2-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day11-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))

    lines = sorted(lines)
    password = 0
    for line in lines:
        key = line.split(":")[0]
        routes[key] = line.split(":")[1].strip().split()

    pp(routes)
    srv2dac = recursion("svr", "dac")
    print("srv2dac", srv2dac)
    srv2fft = recursion("svr", "fft")
    print("srv2fft", srv2fft)
    fft2dac = recursion("fft", "dac")
    print("fft2dac", fft2dac)
    dac2fft = recursion("dac", "fft")
    print("dac2fft", dac2fft)
    fft2out = recursion("fft", "out")
    print("fft2out", fft2out)
    dac2out = recursion("dac", "out")
    print("dac2out", dac2out)

    srv2dac2fft2out = srv2dac * dac2fft * fft2out
    srv2fft2dac2out = srv2fft * fft2dac * dac2out
    print("srv2dac2fft2out", srv2dac2fft2out)
    print("srv2fft2dac2out", srv2fft2dac2out)

    password = srv2dac2fft2out + srv2fft2dac2out

    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 2)




if __name__ == "__main__":
    main()

