#!/usr/bin/python3

import os
from pprint import pp

def is_invalid(s: str) -> bool:
    # check if s is even-length and is exactly some substring repeated twice
    n = len(s)
    if n % 2 != 0:
        return False
    half = n // 2
    return s[:half] == s[half:]

def main():
    # Your code here
    print("Hello, World!")
    file = 'day05-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day05-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day05-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))

    password = 0
    fresh = []
    is_fresh = True
    for line in lines:
        print(line)
        line = line.strip()
        if is_fresh and '-' not in line:
            print("End of fresh list")
            is_fresh = False
            continue
        if is_fresh:
            minmax = line.split('-')
            pp(minmax)
            if len(minmax) != 2:
                print("ERROR: Invalid input")
            min = int(minmax[0])
            max = int(minmax[1])
            print("*",min,"-", max)
            fresh.append([min, max])
            #fresh += range(int(min), int(max)+1)
        if not is_fresh:
            for minmax in fresh:
                if minmax[0] < int(line) < minmax[1]:
                    print(line, minmax)
                    password += 1
                    break

    #pp(fresh)




    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 3)




if __name__ == "__main__":
    main()

