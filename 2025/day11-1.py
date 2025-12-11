#!/usr/bin/python3

import os
from pprint import pp
import sys

password = 0
routes = {}

def recursion(key):
    global password
    if key not in routes:
        print("ERROR: Not found!")
        sys.exit(1)
    for next in routes[key]:
        if next == "out":
            password += 1
        else:
            recursion(next)

def main():
    # Your code here
    print("Hello, World!")
    file = 'day11-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day11-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day11-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))

    lines = sorted(lines)
    # password = 0
    for line in lines:
        key = line.split(":")[0]
        routes[key] = line.split(":")[1].strip().split()

    pp(routes)
    recursion("you")

    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 5)




if __name__ == "__main__":
    main()

