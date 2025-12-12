#!/usr/bin/python3

import os
from pprint import pp
from itertools import permutations
from functools import lru_cache
import sys

def solve_line(line):
    ds = line.find("[")
    de = line.find("]")
    dia = line[ds+1:de]
    js = line.find("{")
    je = line.find("}")
    req = line[js+1:je]
    btns=sorted(line[de+2:js-1].split())
    state = dia.replace("#", ".")
    print(dia, state, btns)
    while True:
        for i,c in enumerate(dia):
            print("-", c, state[i])
            if c == state[i] and c == '.':
                continue
            for b in btns:
                print("*", i, b)
                if str(i) in b:
                    print("trying", b)
                    for p in load_line2btns(b):
                        print("->", p)
                        state = switch_btn(list(state), p)
                        print("=>", state)
                    if str(state) == dia:
                        print("found")
                        sys.exit(0)

    

def perm_for_line(btns, dia, line):
    cmin = -1
    for perm in list(permutations(btns)):
        state = list(dia.replace("#", "."))
        #print("perm:", state, perm)
        count = switch_btns(tuple(state), perm, dia)
        if cmin == -1:
            cmin = count
        elif count < cmin and count != -1:
            cmin = count
        #for btn in perm:
        #    state = switch_btns(state, perm, dia)
        #    print(state, dia)
        #if str(state) == dia:
        #    print("Found!")
        #    break
    print("final for line", line, cmin)
    return cmin

def load_line2btns(line):
    #pp("load_line2btns")
    #pp(line)
    btns=line[1:-1]
    return btns.split(',')

def switch_btn(dia, pos):
    #print("switch_btn", dia, pos)
    #print(dia[int(pos)])
    if dia[int(pos)] == '#':
        dia[int(pos)] = '.'
    else:
        dia[int(pos)] = '#'
    #print("switched", dia)
    return dia

@lru_cache(None)
def switch_btns(state, perm, dia):
    #perm = perm[1:-1]
    #perm = load_line2btns(perm)
    #print("switch_btns", state, perm, dia)
    #poss = str(perm[1:-1]).split(',')
    count = 0
    for p in perm:
        #print("*", p)
        poss = load_line2btns(p)
        for pos in poss:
            #print("->", pos)
            state = switch_btn(list(state), pos)
            #print("=>", state)
        count += 1
        if ''.join(state) == dia:
            #print("Found!", count)
            return count
            #else:
            #print("wrong", ''.join(state), dia)
    return -1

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
    i = 0

    for line in lines:
        solve_line(line)
        break

    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 7)




if __name__ == "__main__":
    main()

