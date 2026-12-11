from typing import Any


import os

def parse(line, acc):
    assert line.startswith("acc = ")
    ops = line.strip().split()
    #print(line, acc, ops)
    if len(ops) > 5 and ops[5] == "if":
        #print("condition!")
        assert ops[6] == "acc"
        if ops[7] == "<":
            #print("checking if acc", acc," < ", ops[8])
            if acc >= int(ops[8]):
                return acc
        if ops[7] == ">":
            #print("checking if acc", acc," > ", ops[8])
            if acc <= int(ops[8]):
                return acc
        #print("condition OK!")
    op1 = acc if ops[2] == "acc" else int(ops[2])
    op2 = acc if ops[4] == "acc" else int(ops[4])
    #print(op1 , ops[3], op2)
    if ops[3] == "+":
        acc = op1 + op2
    elif ops[3] == "-":
        acc = op1 - op2
    #print("====> acc", acc)
    return acc


def parse_file(filename, acc, result):
    with open(filename) as fp:
        for line in fp:
            acc = parse(line, acc)

    if acc == result:
        return True
    return False


def main():
    count = 0
    for acc in range(1, 1000000):
        if acc % 10000 == 0:
            print(acc)
        if parse_file("day11-1.txt", acc, 2026):
            count += 1
    print(f"Found {count} valid initial values")
    assert count == 40
    #parse_file("day11-1.txt")

if __name__ == "__main__":
    main()

