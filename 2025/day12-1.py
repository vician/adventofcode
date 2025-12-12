#!/usr/bin/python3

import os
from pprint import pp
import sys


def main():
    # Your code here
    print("Hello, World!")
    file = 'day12-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day12-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day12-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))

    password = 0
    presents = {}


    p = 0
    for line in lines:
        if line == "":
            print("empty")
            continue
        if "x" in line:
            print("tree")
            xsize = line.split(':')[0]
            xsizesplit = xsize.split('x')
            w = int(xsizesplit[0])
            h = int(xsizesplit[1])
            size = w*h
            print("size:", size)
            regions = (line.split(': ')[1]).split()
            print('r', regions)
            spresent = 0
            for i, region in enumerate(regions):
                #print('*', i, region, presents[i]*int(region))
                spresent += presents[i]*int(region)
            print(spresent, size)
            if spresent <= size:
                password += 1
        else:
            if ":" in line:
                p = int(line.split(":")[0])
                print("new present", p)
                presents[p] = 0
            else:
                presents[p] += line.count('#')
                print("existing present", p, presents[p])



    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 2)




if __name__ == "__main__":
    main()

