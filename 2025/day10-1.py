#!/usr/bin/python3

import os
from pprint import pp
from itertools import permutations
from functools import lru_cache
import sys
import collections

def try_btn(state, target, btns, count, last=9999999, h=""):
    if state == target:
        return count
    if count > 10:
        return 1000
    print(count, state, target, "h:", h)
    dobtn = {}
    for b in btns:
        if b == last:
            continue
        n = ((state ^ b) ^ target).bit_count()
        if n not in dobtn:
            dobtn[n] = [b]
        else:
            dobtn[n].append(b)
    # dobtn = sorted(dobtn)
    dobtn = collections.OrderedDict(sorted(dobtn.items()))
    pp(dobtn)
    best = 999
    for i, l in dobtn.items():
        for b in l:
            state = state ^ b
            newbest = try_btn(state, target, btns, count + 1, b)
            if newbest < best:
                 best = newbest
    print("best:", best)
    return best

#@lru_cache(None)
def perm_for_line(dia, btns):
    return try_btn(0, dia, btns, 0)
    print(dia, btns)
    cmin = -1
    count = 0
    state = 0
    while True:
        minchanges = 10
        dobtn = 0
        for b in btns:
            print("b:", b)
            n = state ^ b
            if n.bit_count() < minchanges:
                dobtn = n
        if dobtn == 0:
            print("ERROR, can't find")
            sys.exit(1)
        count += 1
        if state == dia:
            if cmin == -1:
                cmin = count
                break
            elif count < cmin and count != -1:
                cmin = count
    return cmin
    sys.exit(1)
    for perm in list(permutations(btns)):
        state = 0
        #print("perm:", state, perm)
        count = 0
        for p in perm:
            count += 1
            if count == 10:
                break
            #print(state, p)
            state = state ^ p
            #print("=>", state)
            if state == dia:
                #print("found!")
                if cmin == -1:
                    cmin = count
                elif count < cmin and count != -1:
                    cmin = count
        #count = switch_btns(tuple(state), perm, dia)
            #if cmin == -1:
        #cmin = count
            # elif count < cmin and count != -1:
        #cmin = count
        #for btn in perm:
        #    state = switch_btns(state, perm, dia)
        #    print(state, dia)
        #if str(state) == dia:
        #    print("Found!")
        #    break
    print("final for line", cmin)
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

#@lru_cache(None)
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
        if count > len(dia):
            #print("aborting", count)
            return -1
    return -1

def dia2bin(dia):
    r = ''
    for c in dia:
        if c == '#':
            r += '1'
        else:
            r+= '0'
    return int(r, 2)

def btns2bin(btns, length):
    # pp(btns)
    r = []
    for btn in btns:
        a = ""
        e = btn[1:-1].split(',')
        #print(e)
        for i in range(length):
            if str(i) in e:
                a += '1'
            else:
                a += '0'
        r.append(int(a, 2))
    return r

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
        print(i, line)
        ds = line.find("[")
        de = line.find("]")
        dia = line[ds+1:de]
        diabin = dia2bin(dia)
        js = line.find("{")
        je = line.find("}")
        req = line[js+1:je]
        btns = btns2bin(line[de+2:js-1].split(), len(dia))
        print("  dia:", diabin, "btns:",btns)
        if diabin in btns:
            print("Quickly solved")
            password += 1
        else:
            if i in [13]:
                i += 1
                print("skip")
                continue
            cmin = perm_for_line(diabin, tuple(btns))
            #cmin = perm_for_line(tuple(btns), dia, line)
            password += cmin
        break
        i+=1

    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 7)




if __name__ == "__main__":
    main()

