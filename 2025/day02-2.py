#!/usr/bin/python3

import os

def is_invalid(s: str) -> bool:
    # check if s is even-length and is exactly some substring repeated twice
    n = len(s)
    if n < 2:
        return False
    for i in range(1, n):
        x = ""
        print("trying", s[:i])
        for j in range(0, n):
            x = s[:i] + "" + x
            print(i, j, "=>", x)
            if len(x) >= n:
                break
        print(x, "==", s)
    if s == x:
        return True
    return False

def main():
    # Your code here
    print("Hello, World!")
    file = 'day02-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day02-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day02-input.txt'
    with open(file) as fp:
        lines = fp.read().split(',')
        print("loaded", len(lines))

    password = 0
    for line in lines:
        line = line.strip()
        if '-' not in line:
            print("ERROR: Invalid input")
            os.exit(0)
        minmax = line.split('-')
        if len(minmax) != 2:
            print("ERROR: Invalid input")
            os.exit(0)
        min = minmax[0]
        max = minmax[1]
        print("*",min,"-", max)
        for x in range(int(min), int(max)+1):
            if is_invalid(str(x)):
                print(x, "invalid")
                password += x
            else:
                print(x,"valid")



    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 4174379265)




if __name__ == "__main__":
    main()

