from typing import Any


import os
import sys

def main():
    # Your code here
    print("Hello, World!")
    with open('day01-1.txt') as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))
    n: dict[int, int] = {}
    for line in lines:
        if line in n:
            n[line]+=1
        else:
            n[line]=1
    sorted_dict = dict(sorted(
        n.items(),
        key=lambda item: item[1],
        reverse=True
    ))
    print(sorted_dict)
    list_dict = list(sorted_dict)
    result = int(list_dict[0]) * int(list_dict[1]) * int(list_dict[2])
    print(result)
    sys.exit(0)

if __name__ == "__main__":
    main()

