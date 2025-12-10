#!/usr/bin/python3

import os
from pprint import pp
from itertools import permutations

def load_line2btns(line):
    pp("load_line2btns")
    pp(line)
    btns=line[1:-1]
    return btns.split(',')

def switch_btn(dia, pos):
    print("switch_btn", dia, pos)
    print(dia[int(pos)])
    if dia[int(pos)] == '#':
        dia[int(pos)] = '.'
    else:
        dia[int(pos)] = '#'
    print("switched", dia)
    return dia

def switch_btns(dia, perm):
    perm = perm[1:-1]
    #perm = load_line2btns(perm)
    print("switch_btns", dia, perm)
    #poss = str(perm[1:-1]).split(',')
    for p in perm:
        print("*", p)
        poss = load_line2btns(p)
        for pos in poss:
            print("->", pos)
            dia = switch_btn(dia, pos)
            print("=>", dia)
    return dia

def main():
    # Your code here
    print("Hello, World!")
    file = 'day10-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day10-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day10-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))

    password = 0

    for line in lines:
        print(line)
        ds = line.find("[")
        de = line.find("]")
        dia = line[ds+1:de]
        js = line.find("{")
        je = line.find("}")
        req = line[js+1:je]
        btns=line[de+2:js-1].split()
        print("diagram:", dia, "req:", req, "btns:",btns)
        min = 0
        for perm in list(permutations(btns)):
            state = list(dia.replace("#", "."))
            print(state, perm)
            for btn in perm:
                state = switch_btns(state, perm)
                print(state, dia)
                if str(state) == dia:
                    print("Found!")
                    break
            if str(state) == dia:
                print("Found!")
                break
        break

    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 7)




if __name__ == "__main__":
    main()

