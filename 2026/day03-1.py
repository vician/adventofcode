from typing import Any


import os
import sys

def find_corner(x, y, values):
    if x >= len(values):
        return False
    if y >= len(values[x]):
        return False
    if values[x][y] == "#":
        return True
    return False

def parse(file, result=None):
    values = []
    print(file)
    with open(file, encoding="utf-8") as file:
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
            #print("-",c, x, y)
            for z in range(1, len(line)):
                if find_corner(x + z, y, values) and find_corner(x, y+z, values) and find_corner(x + z, y + z, values):
                    count += 1
    print("result", count)

    if result is not None:
        assert count == result

def main():
    # Your code herea
    print("Hello, World!")
    parse("day03-1e1.txt", 1)
    parse("day03-1e2.txt", 1)
    parse("day03-1e3.txt", 1)
    parse("day03-1e4.txt", 1)

    parse("day03-1e5.txt", 2)
    parse("day03-1e6.txt", 2)
    parse("day03-1e7.txt", 2)
    parse("day03-1e8.txt", 2)

    parse("day03-1e9.txt", 5)
    parse("day03-1e10.txt", 30)
    
    parse("day03-1.txt")


if __name__ == "__main__":
    main()

