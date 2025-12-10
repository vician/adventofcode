#!/usr/bin/python3

import os
import sys
from pprint import pp

def range_intersect(r1, r2):
    return len(range(max(r1.start,r2.start), min(r1.stop,r2.stop))) or 0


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
        # print(line)
        line = line.strip()
        if '-' not in line:
            print("End of fresh list")
            break
        minmax = line.split('-')
        # pp(minmax)
        if len(minmax) != 2:
            print("ERROR: Invalid input")
        cmin = int(minmax[0])
        cmax = int(minmax[1])
        fresh.append([cmin, cmax])
        #fresh.append(line)
        # print("*",cmin,"-", cmax)

    fresh = sorted(fresh)
    # pp(fresh)
    
    merged = [fresh[0]]
    for c in fresh:
        cs = c[0]
        ce = c[1]
        ps = merged[-1][0]
        pe = merged[-1][1]
        print("* c:", cs, "-", ce," vs. p:", ps, "-", pe)
        if cs <= pe+1:
            if ce > pe:
                merged[-1][1] = ce
        else:
            merged.append(c)
        continue
        if ps <= cs and ce <= pe:
            print("c is inside p")
            continue
        if cs < ps and pe < ce:
            merged[-1][0] = cs
            merged[-1][1] = ce
            print('c is bigger than p', merged[-1])
            continue
        if ps < cs and pe < ce and cs <= pe:
            merged[-1][0] = ps
            merged[-1][1] = ce
            print('c bigger from right than p', merged[-1])
            continue
        print("outside")
        merged.append(c)

    pp(merged)

    for m in merged:
        password += m[1] - m[0] + 1

    print("Password: ", password)

    if 'KNOWN' in os.environ:
        print("Is password correct?", password == 353716783056994)
        print("Diff:", 353716783056994 - password)
    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 14)




if __name__ == "__main__":
    main()

