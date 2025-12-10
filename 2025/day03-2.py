#!/usr/bin/python3

import os
from itertools import combinations

nb = 12

def joltage(battery, count=12):
    pos = 0
    l = len(battery)
    cells = []
    for i in range(count):
        a = max(list(battery[pos:l - (count - i - 1)]))
        print(a, pos, l - (count - i - 1))
        cells.append(a)
        pos += battery[pos:].index(a) + 1
    return int(''.join(cells))

#def largest_joltage(line):
#    max_joltage = 0
#    for x in list(combinations(line,nb)):
#        s = ''.join(x)
#        if int(s) > max_joltage:
#            max_joltage = int(s)
#    print(max_joltage)
#    return max_joltage

def largest_joltage(line):
    max_joltage = 0
    index = [x for x in range(0, nb)]
    while True:
        joltage =""
        for i in range(0, nb):
            joltage = joltage+line[index[i]]
            print(joltage)
        if int(joltage) > max_joltage:
            max_joltage = int(joltage)
            break
        # New index?!
    print("=", max_joltage)
    return max_joltage

def main():
    # Your code here
    print("Hello, World!")
    file = 'day03-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day03-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day03-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))

    password = 0
    for line in lines:
        line = line.strip()
        print(line)
        password += joltage(line)




    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 3121910778619)




if __name__ == "__main__":
    main()

