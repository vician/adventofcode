from typing import Any


import os
import sys

def decode_program(program):
    pattern = "roygbv"
    i = 0
    s = 0
    for c in program:
        n = pattern.find(c)
        if n == -1:
            print("ERROR: Can't find", c, "in", pattern)
        if n == i:
            if s != 0:
                s += len(pattern)
            else:
                print("First char")
        if n > i:
            s += n - i
            i = n
        if n < i:
            s += len(pattern) - i + n
            i = n

        
        #print(c, end="\n")
    print(program, "result:",s)

def main():
    # Your code herea
    print("Hello, World!")
    decode_program("obbvb")
    decode_program("vbgyor")
    decode_program("vvvvvv")

    with open("day02-1.txt", "r", encoding="utf-8") as file:
        for line in file:
            decode_program(line.strip())


if __name__ == "__main__":
    main()

