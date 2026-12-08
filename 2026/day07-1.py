from typing import Any


import os
import sys

def parse(lines, resultX=None, resultY=None):
    known = {}
    unknown = {}
    print("loaded", len(lines))
    # Do the exact known coordinates!
    for line in lines:
        words = line.split()
        print(words)
        assert words[1] == "is"
        # Known coordination
        if words[2] == "at":
            xy = words[3].split(",")
            known[words[0]] = (int(xy[0]), int(xy[1]))
            continue
        unknown[words[0]] = words[2:]
        

    print("known", known)
    print("unknown", unknown)
    while len(unknown) > 0:
        c  = next(iter(unknown))
        line = unknown[c]
        print("checking", c, line)
        if line[1] == "from":
            if line[2] in known:
                print("found", line[2], known[line[2]])
                xy = line[0].split(",")
                known[c] = (known[line[2]][0] + int(xy[0]), known[line[2]][1] + int(xy[1]))
                print(c, known[c])
                unknown.pop(c)
        if line[1] == "between":
            print("between", line[2], line[3])
            sys.exit(1)
        print("known", known)
        print("unknown", unknown)
        c  = next(iter(unknown))
    #if resultX is not None and resultY is not None:
    #    assert together == result

def main():
    with open('day07-1e.txt') as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))
    parse(lines, 10185, 13797)

if __name__ == "__main__":
    main()

