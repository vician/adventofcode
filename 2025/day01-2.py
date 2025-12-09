#!/usr/bin/python3

import os

def main():
    # Your code here
    print("Hello, World!")
    file = 'day01-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day01.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))
        #for line in fp:
        #    print(line)

    i = 50
    passd = 0

    for line in lines:
        # print(line)
        old = i
        opassd = passd
        number = int(line[1:])
        # print(number)
        # print(old, "->", line)
        if line[0] == 'R':
            i += number
            # print('right')
        elif line[0] == 'L':
            i -= number
        else:
            print("ERROR!")
            os.exit(1)

        while i > 99:
            i -= 100
            passd += 1
        
        while i < 0:
            i += 100
            passd += 1

        if old % 100 == 0 and line[0] == 'L':
            passd -= 1

        if i % 100 == 0 and line[0] == 'L':
            passd += 1



        # if i % 100 == 0:
        #    passd += 1
        print(old, "->", line, "=>", i, "(", opassd, "+", (passd-opassd), "=", passd, ")")



    print("Finished on position:", i)
    print("Password: ", passd)

    if 'KNOWN' in os.environ:
        print("Is password correct?", passd == 6695)




if __name__ == "__main__":
    main()

