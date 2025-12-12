#!/usr/bin/python3

import os
from pprint import pp
import sys
from functools import lru_cache

lines = []

def find_all(s, c):
    idx = s.find(c)
    while idx != -1:
        yield idx
        idx = s.find(c, idx + 1)

@lru_cache(None)
def path(row, c):
    global lines
    if row +1 == len(lines):
        print("end")
        return 1
    next = lines[row+1][c]
    #print(next)
    count = 0
    if next == '.':
        count += path(row+1,c)
    if next == '^':
        count += path(row+1,c-1)
        count += path(row+1,c+1)
    return count

def main():
    global lines
    # Your code here
    print("Hello, World!")
    file = 'day07-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day07-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day07-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))

    password = 0
    c = lines[0].index('S')
    print("first line:", c)
    password = path(1, c)


    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 40)




if __name__ == "__main__":
    main()

