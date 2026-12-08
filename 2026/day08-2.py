from typing import Any


import os
import sys
import itertools


def parse(seed, start=60, length=8, result=None):
    start += 100000000000000
    print("parse", seed, start, length)
    line = seed
    i = 1
    while len(line) < start + length:
        if i % 1000000 == 0:
            print("i", i, "line length", len(line))
            #print("i", i, "line length", len(line))
        #print("i", i, "line", line)
        new = (line[i-1:i-1+i])
        new_r = new[::-1]
        #print("new", new, new_r)
        line += new_r
        i += 1
        if i == 100+100000000000000:
            raise RuntimeError("Too many iterations")
    
    print(line)
    password = line[start-1:start-1+length]
    print("result >", password, "<")
    if result is not None:
        assert password == result

def main():
    # Your code here
    print("Hello, World!")

    parse("abcde", 60, 8, "edebcaac")
    return
    parse("kjfvqbtp", 1506, 16)


if __name__ == "__main__":
    main()

