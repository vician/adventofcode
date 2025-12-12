#!/usr/bin/python3

import os
from pprint import pp
import sys
import itertools

def max_area(tiles):
    max_area = 0
    for t in itertools.combinations(tiles, 2):
        print(t)
        max_area = max(max_area, (abs(t[0][0] - t[1][0]) + 1) * (abs(t[0][1] - t[1][1]) + 1))
    return max_area
def main():
    # Your code here
    print("Hello, World!")
    file = 'day09-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day09-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day09-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))


    password = 0
    tiles = []
    for line in lines:
        if ',' not in line:
            print("Wrong input")
            sys.exit(1)
        t = line.split(',')
        tiles.append([int(t[0]), int(t[1])])


    tiles = sorted(tiles)
    pp(tiles)

    password = max_area(tiles)


    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 50)




if __name__ == "__main__":
    main()

