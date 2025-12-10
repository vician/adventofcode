#!/usr/bin/python3

import os
from pprint import pp


def main():
    # Your code here
    print("Hello, World!")
    file = 'day08-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day08-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day08-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))

    password = 0

    for line in lines:



    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 40)




if __name__ == "__main__":
    main()

