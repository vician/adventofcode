#!/usr/bin/python3

import os
import sys
from pprint import pp

def main():
    # Your code here
    print("Hello, World!")
    file = 'day05-final2.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day05-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day05-input2.txt'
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
        cmax = int(minmax[1]) + 1 
        fresh.append([cmin, cmax])
        #fresh.append(line)
        # print("*",cmin,"-", cmax)

    fresh = sorted(fresh)
    # pp(fresh)
    

    for i in range(0, len(fresh)):
        password += max(fresh[i]) - min(fresh[i])
        print("*", fresh[i],max(fresh[i]) - min(fresh[i]) , "p:", password)
        for j in range(i+1, len(fresh)):
            #inter = range(max(min(fresh[i]),min(fresh[j])), min(max(fresh[i]),max(fresh[j]))+1)
            inter = min(max(fresh[i]), max(fresh[j])) - max(min(fresh[i]), min(fresh[j]))
            if (inter > 0):
                print(" vs.", fresh[j])
                password -= inter
                print("  =>", inter)



    print("Password: ", password)

    if 'KNOWN' in os.environ:
        print("Is password correct?", password == 353716783056994)
        print("Diff:", 353716783056994 - password)
    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 14)




if __name__ == "__main__":
    main()

