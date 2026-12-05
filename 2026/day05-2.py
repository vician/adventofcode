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

def inter(buttons, total, *found):
    if len(total) > 5:
        if total not in found:
            found.append(total)
        return false
    for button in buttons:
        if not iter(buttons, press_button(total, button), *found)

def parse(buttons, result=None):
    found = []
    together = 0

    together = iter(buttons, together, &found)
    print("result", together)
    if result is not None:
        assert together == result

def main():
    # Your code here
    print("Hello, World!")

    parse("[9] [*9] [/2] [1->9] [oct] [bksp]".split(), 35332647)

    return
    with open('day05-1.txt') as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))
    for line in lines:
        parse(line.split())

if __name__ == "__main__":
    main()

