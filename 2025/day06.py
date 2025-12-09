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
    file = 'day06-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day06-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day06-input.txt'
    lines = []
    for line in reversed(list(open(file))):
        lines.append(line.rstrip())
        print(line.rstrip())


    password = 0
    first_line = True
    operations = []
    sums = []
    for line in lines:
        numbers = line.split()
        #if first_line:
        #    operations
        print(line)
        for i, number in enumerate(numbers):
            print(i, number)
            if first_line:
                operations.append(number)
                if number == '+':
                    sums.append(0)
                if number == '*':
                    sums.append(1)
            else:
                if operations[i] == '+':
                    sums[i] += int(number)
                if operations[i] == '*':
                    sums[i] = sums[i] * int(number)
        if first_line:
            first_line = False

    if len(operations) != len(sums):
        print("ERROR!")
    print("sums:")
    for sum in sums:
        print(sum)
        password += sum

    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 4277556)




if __name__ == "__main__":
    main()

