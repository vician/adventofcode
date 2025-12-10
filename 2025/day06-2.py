#!/usr/bin/python3

import os
from pprint import pp

def rev(s):
    return int(''.join(reversed(s)))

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
        lines.append(line)
        print(line.rstrip())


    password = 0
    operations = []
    sums = []
    # Get first (actually the last line)
    line = lines[0]
    numbers = list(line)
    op = ''
    x = -1
    n = ''
    print("last line:", line, numbers)
    for i, number in enumerate(numbers):
        print(i, number)
        operations.append(number)
        n = ''
        for j in range(1, len(lines)):
            c = lines[j][i]
            print("c:", c)
            n += c
        if n.rstrip() == '':
            print("sum:", sums[x])
            continue
        print(rev(n))
        if number == '+':
            x += 1
            op = '+'
            print("sum")
            sums.append(rev(n))
            continue
        elif number == '*':
            x += 1
            op = '*'
            print("mul")
            sums.append(rev(n))
            continue
        if op == '+':
            sums[x] += rev(n)
        if op == '*':
            sums[x] = sums[x] * rev(n)
    # Unfinished sum
        # if op == '+':
        #     sums[x] += rev(n)
        # if op == '*':
        #     sums[x] = sums[x] * rev(n)
    pp(sums)
    
    for sum in sums:
        print(sum)
        password += sum

    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 3263827)




if __name__ == "__main__":
    main()

