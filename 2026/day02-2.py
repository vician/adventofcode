from typing import Any


import os
import sys

def decode_program(program, answer=None):
    print(program)
    pattern = "roygbv"
    best = "rvbgyo"
    i = 0
    ip = 0
    s = 0
    if program.find('r') == -1:
        print("ERROR! Can't find r in ", program)
        return
    for c in best:
        i = pattern.find(c)
        if program.count(c) <= 0:
            continue
        s += (program.count(c) - 1) * len(pattern)# - ((j - j)%len(pattern))
        if i == ip:
            s += len(pattern)
        if i > ip:
            s += i - ip
        if i < ip:
            s += len(pattern) - ip + i
        program = program.replace(c, "")
        #print(c, s, program, i, ip, i - ip)
        ip = i
    print("result", s)
    if answer is not None:
        assert s == answer

def main():
    # Your code herea
    print("Hello, World!")
    decode_program("rybryb", 32)
    decode_program("vrvbvg", 33)
    decode_program("groovyyoyo", 55)
    decode_program("roygbvroygbvroygbv", 103)

    #sys.exit(0)

    with open("day02-1.txt", "r", encoding="utf-8") as file:
        for line in file:
            decode_program(line.strip())


if __name__ == "__main__":
    main()

