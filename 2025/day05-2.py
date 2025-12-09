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
    for line in lines:
        print(line)
        line = line.strip()
        if '-' not in line:
            print("End of fresh list")
            break
        minmax = line.split('-')
        pp(minmax)
        if len(minmax) != 2:
            print("ERROR: Invalid input")
        min = int(minmax[0])
        max = int(minmax[1])
        print("*",min,"-", max)
        found = False
        for minimax in fresh:
            print("vs.", minimax)
            if min >= minimax[0] and max <= minimax[1]:
                # Whole new IDs are already covered
                print("Whole new IDs are already covered")
                found = True
                break
            if max < minimax[0] or min > minimax[1]:
                # Whole new IDs are not covered
                continue
            if min < minimax[0] and max > minimax[1]:
                password += (minimax[0] - min) + (minimax[1] - max)
                minimax[0] = min
                minimax[1] = max
                print("New IDs are bigger than the already covered", password)
                print("=>", minimax)
                found = True
                break
            if min < minimax[0] and max <= minimax[1]:
                password += (minimax[0] - min)
                minimax[0] = min
                found = True
                print("New IDs are partially covered but some lowers are not", password)
                print("=>", minimax)
                break
            if min >= minimax[0] and max > minimax[1]:
                password += (max - minimax[1])
                minimax[1] = max
                found = True
                print("New IDs are partially covered but some highers are not", password)
                print("=>", minimax)
                break
        if not found:
            password += (max - min) + 1
            print("not included", password)
            fresh.append([min, max])

    #pp(fresh)




    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 14)




if __name__ == "__main__":
    main()

