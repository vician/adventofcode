from typing import Any


import os
import sys
import itertools

def press_button(value, button):
   #print("parse_button", button, value)
    if button == "[oct]":
        #print("oct", value)
        return int(format(value,'o'))
    if button == "[bksp]":
        if value < 10:
            return 0
        return int(str(value)[0:-1])
    if button[1] == "*":
        return int(value*int(button[2:-1]))
    if button[1] == "/":
        return int(value/int(button[2:-1]))
    if button[2] == "-":
        return int(str(value).replace(button[1], button[4]))
    # Normal number
    if value == 0:
        return int(button[1:-1])
    else:
        return int(str(value)+button[1:-1])

def parse(line, result=None):
    for button in line.split():
        print("btn", button[1:-1])
    found = []
    together = 0
    for count in range(1, 4):
        for perm in itertools.product(line.split(), repeat=count):
            value = 0
            #print(perm)
            for p in perm:
                value = press_button(value, p)
            #print("=", value)
            if value not in found:
                print(value, perm)
                found.append(value)
                together += value
    print(found)
    print("result", together)
    if result is not None:
        assert together == result

def main():
    # Your code here
    print("Hello, World!")

    parse("[9] [*9] [/2] [1->9] [oct] [bksp]", 4268)

    with open('day05-1.txt') as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))
    for line in lines:
        parse(line)

if __name__ == "__main__":
    main()

