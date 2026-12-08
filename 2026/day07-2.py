from typing import Any


import os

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
    while unknown:
        progress = False
        for c, line in list(unknown.items()):
            print("checking", c, line)
            if line[1] == "from" and line[2] in known:
                print("found", line[2], known[line[2]])
                xy = line[0].split(",")
                known[c] = (known[line[2]][0] + int(xy[0]), known[line[2]][1] + int(xy[1]))
                print(c, known[c])
                unknown.pop(c)
                progress = True
            if line[0] == "between" and line[1] in known and line[3] in known:
                print("found", line[2], known[line[3]])
                known[c] = ((known[line[1]][0] + known[line[3]][0]) // 2, (known[line[1]][1] + known[line[3]][1]) // 2)
                print(c, known[c])
                unknown.pop(c)
                progress = True
        print("known", known)
        print("unknown", unknown)
        print("==================")
        if not progress:
            for c in ["S", "NCPMSK", "X", "PJ", "WGG", "TMN", "JJGW", "QNKP", "QMF, "JJGW"]:
                if c in known:
                    print(c, known[c])
            if resultX is not None and resultY is not None:
                assert resultX == known["SHOVEL"][0]
                assert resultY == known["SHOVEL"][1]
            raise RuntimeError(f"Unable to resolve remaining entries: {unknown}")

def main():
    with open('day07-2.txt') as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))
    parse(lines, 10185, 13797)

if __name__ == "__main__":
    main()

