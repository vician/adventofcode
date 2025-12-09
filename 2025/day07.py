#!/usr/bin/python3

import os
from pprint import pp

def find_all(s, c):
    idx = s.find(c)
    while idx != -1:
        yield idx
        idx = s.find(c, idx + 1)

def main():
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

    for row in range(0, len(lines)):
        print(lines[row])
        if row == 0:
            # Looking for a start
            lines[row] = lines[row].replace('S', '|')
        #lines[row] = list(lines[row])
        if row +1 == len(lines):
            # Do not process the last line
            break
        current = 0
        for i in find_all(lines[row], '|'):
            current += 1
            # lines[row+1] = list(lines[row+1])
            print('found', i)
            next = lines[row+1][i]
            # print(next)
            if next == '.':
                lines[row+1] = lines[row+1][0:i] + "|" + lines[row+1][i+1:]
            if next == '^':
                lines[row+1] = lines[row+1][0:(i-1)] + "|^|" + lines[row+1][i+2:]
                password += 1
        #next = len(list(find_all(lines[row], '^')))
        #password += next
        #print("found", current, "in current line")
        #print("found", next, "in next line")
        #password += next - current
        print("password", password)
        
        #break # just test
 
    pp(lines)



    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 21)




if __name__ == "__main__":
    main()

