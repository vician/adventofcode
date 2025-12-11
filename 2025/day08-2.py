#!/usr/bin/python3

import os
from pprint import pp
import sys
import itertools
import numpy

def get_point(points, row):
    d = points[row].split(',')
    x = int(d[0])
    y = int(d[1])
    z = int(d[2])
    return numpy.array((x,y,z))

def distance(x, points):
    a = get_point(points, x[0])
    b = get_point(points, x[1])
    return numpy.sqrt(numpy.dot(a - b, a - b))

def sort_points(points, count=2):
    boxes = {}
    for x in itertools.combinations(range(len(points)),count):
        d = distance(x, points)
        # print(x, d)
        if int(d) not in boxes:
            boxes[int(d)] = [x]
        else:
            boxes[int(d)].append(x)
            # sys.exit(1)
    # pp(sboxes)
    return dict(sorted(boxes.items()))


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
        points = fp.read().splitlines()
        print("loaded", len(points))


    sboxes = sort_points(points)
    # pp(sboxes)
    i = 0
    for items in sboxes:
        #if i >= 10: break
        for pair in sboxes[items]:
            print(pair[0], pair[1], get_point(points, pair[0]), get_point(points, pair[1]))
        print("----")
        i+=1

    circuits = []
    #used = ()
    j = 0
    last = ()
    for items in sboxes:
        #pp(circuits)
        # if j >= 1000: break
        for pair in sboxes[items]:
            print("p:", pair)
            #print("u:", used)
            ai = -1
            bi = -1
            for i, c in enumerate(circuits):
                if pair[0] in c and pair[1] in c:
                    ai = i
                    bi = i
                if pair[0] in c:
                    ai = i
                if pair[1] in c:
                    bi = i
            if ai == -1 and bi == -1:
                print("Not found")
                circuits.append(pair)
                last = pair
                #used += (pair)
            if ai != -1 and bi == -1:
                print("adding second")
                circuits[ai] += (pair[1],)
                last = pair
                #used += (pair[1],)
            if ai == -1 and bi != -1:
                print("adding first")
                circuits[bi] += (pair[0],)
                last = pair
                #used += (pair[0],)
            if ai != -1 and bi != -1 and ai != bi:
                print("connecting circuits")
                circuits[ai] += circuits[bi]
                circuits[bi] = ()
                last = pair
            j+=1
    #print("circuits:")
    #circuits = sorted(circuits, key=len, reverse=True)
    #pp(circuits)
    a = get_point(points, last[0])
    b = get_point(points, last[1])
    print("last:", last, a, b)
    print(a[0], b[0])
    
    password = a[0]*b[0]

    #for key, points in sboxes.items():
    #    print(key, points)


    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 25272)




if __name__ == "__main__":
    main()

