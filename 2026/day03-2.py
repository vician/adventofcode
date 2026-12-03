from typing import Any


import os
import sys

def find_corner(x, y, values):
    #print("f",x,y)
    if x < 0 or y < 0:
        return False
    if x >= len(values):
        return False
    if y >= len(values[x]):
        return False
    if values[x][y] == "#":
        #print("found", x, y)
        return True
    return False

def parse(filename, result=None):
    values = []
    print(filename)
    with open(filename, encoding="utf-8") as file:
        #values = [[x for x in line.split()] for line in file]
        for line in file:
            values.append(list(line.strip()))

    #print(values)

    count = 0

    for x, line in enumerate(values):
        assert len(line) == len(values)

        for y, c in enumerate(line):
            if c == ".":
                continue
            #print("-",c, x, y, "z max", len(line), "w max", max(x,y))
            for z in range(1, len(line)): 
                #print("z", z)
                # not rotated
                if find_corner(x + z, y, values) and find_corner(x, y + z, values) and find_corner(x + z, y + z, values):
                    count += 1
                    #print("shouldnt happen")
                else:
                    # rotated left
                    #print("rotated left",x,y,z,max(x,y))
                    for w in range(1, max(x,y)+1):
                        #print("w", w)
                        if find_corner(x + z, y - w, values) and find_corner(x + w, y + z, values) and find_corner(x + z + w, y - w + z, values):
                            count += 1
                    # rotated right
                    #print("rotated right",x,y,z, max(x,y))
                    for w in range(1, max(x,y)+1):
                        if find_corner(x + w, y - z, values) and find_corner(x + z, y + w - z, values) and find_corner(x + z + w, y - z, values):
                            count += 1
    print("result", filename, count)

    if result is not None:
        assert count == result

def main():
    # Your code herea
    print("Hello, World!")
    parse("day03-2e1.txt", 1)
    parse("day03-2e2.txt", 1)
    parse("day03-2e3.txt", 1)
    parse("day03-2e4.txt", 1)
    parse("day03-2e5.txt", 1)

    parse("day03-2e6.txt", 6)
    parse("day03-2e7.txt", 6)

    parse("day03-2e8.txt", 5)
    return

    #parse("day03-2e9.txt", 196)
    
    parse("day03-2.txt")


if __name__ == "__main__":
    main()

