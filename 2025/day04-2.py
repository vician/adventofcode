#!/usr/bin/python3

import os
from pprint import pp

def check(lines, row, col):
    if row >= len(lines):
        #print("line over", len(lines))
        return 0
    if row < 0:
        #print("line under 0")
        return 0
    if col >= len(lines[row]):
        #print("col over")
        return 0
    if col < 0:
        #print("col under 0")
        return 0
    if lines[row][col] == "@":
        return 1
    return 0



def check_surroundings(lines, row, col):
    if lines[row][col] != "@":
        #print(row, col, False)
        return 0
    sum = 0
    sum += check(lines, row-1, col-1)
    sum += check(lines, row-1, col)
    sum += check(lines, row-1, col+1)
    sum += check(lines, row, col-1)
    sum += check(lines, row, col+1)
    sum += check(lines, row+1, col-1)
    sum += check(lines, row+1, col)
    sum += check(lines, row+1, col+1)
    if sum < 4:
        line = list(lines[row])
        line[col] = "x"
        lines[row] = line
        #lines[row] = ''.join(line)
        #print(row, col, sum, True)
        return 1
    else:
        #print(row, col, sum, False)
        return 0



def main():
    # Your code here
    print("Hello, World!")
    file = 'day04-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day04-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day04-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))

    pp(lines)

    password = 0
    while True:
        old = password
        for row in range(0, len(lines)):
            print(lines[row])
            for col in range(0, len(lines[row])):
                password += check_surroundings(lines, row, col)
        if (old == password and row == len(lines) -1 ):
            break

    pp(lines)


    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 43)




if __name__ == "__main__":
    main()

