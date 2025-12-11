#!/usr/bin/python3

import os
from pprint import pp
import sys
import itertools
import numpy

def distance(x):
    return numpy.sqrt(numpy.dot(x[0] - x[1], x[0] - x[1]))
    return numpy.linalg.norm(x[0]-[1])

def sort_points(boxes, count=2):
    sboxes = {}
    for x in itertools.combinations(boxes,count):
        d = distance(x)
        # print(x, d)
        if int(d) not in sboxes:
            sboxes[int(d)] = [x]
        else:
            sboxes[int(d)].append(x)
            # sys.exit(1)
    # pp(sboxes)
    return dict(sorted(sboxes.items()))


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
    boxes = []

    for line in lines:
        p =line.split(',')
        boxes.append(numpy.array((int(p[0]),int(p[1]),int(p[2]))))

    #boxes=sorted(boxes)


    sboxes = sort_points(boxes)
    pp(sboxes)

    circuits = []
    for pair in sboxes:
        print(pair)
        if len(circuits) == 0:
            print("empty, adding")
            circuits.append(pair)
            continue
        for c in circuits:
            if pair[0] in c:
                print("adding second")
                c.append(pair[1])
            if pair[1] in c:
                print("adding first")
                c.append(pair[0])
    pp(circuits)

    #for key, points in sboxes.items():
    #    print(key, points)


    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 40)




if __name__ == "__main__":
    main()

