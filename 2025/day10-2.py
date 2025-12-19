#!/usr/bin/python3

import os
from pprint import pp
import itertools
from functools import lru_cache
import sys
import collections

#def zero_state()

def greatest_common_divisor(A):
    iterator = 1
    factor = 1
    a_length = len(A)
    smallest = 99999

    #get the smallest number
    for number in A: #iterate through array
        if number < smallest: #if current not the smallest number
            smallest = number #set to highest
    
    while iterator <= smallest: #iterate from 1 ... smallest number
        for index in range(0, a_length): #loop through array
            if A[index] % iterator != 0: #if the element is not equally divisible by 0
                break #stop and go to next element
            if index == (a_length - 1): #if we reach the last element of array
                factor = iterator #it means that all of them are divisibe by 0
        iterator += 1 #let's increment to check if array divisible by next iterator
       #print the factor
    #print(factor)
    
    print("The highest common factor of: ",factor)

def change_state(state, btn):
    state[btn]

def try_line_count(state, target, btns, count, max_count):
    if count == max_count:
        return None
    if state == target:
        return count
    for bs in btns:
        newstate = state.copy()
        print(bs)
        for b in bs:
            newstate[b] += 1
            print(b, newstate)
        #found = try_line_count(newstate, target, btns, count+1, max_count)
        if found != None:
            return found
    return None

@lru_cache(None)
def try_perm(perm, dia):
    state = [0]*len(dia)
    #print("perm:", perm, state)
    for p in perm:
        for b in p:
            #print(state, b)
            state[b] += 1
            #print("=>", state)
            if state == list(dia):
                return True
    return False

@lru_cache(None)
def perm_for_line(dia, btns):
    solved = False
    count = max(dia)
    while not solved:
        count += 1
        if count == 50:
            print("ERROR! I can;t find it")
            sys.exit(1)
            break
        for perm in list(itertools.combinations_with_replacement(btns, count)):
            if try_perm(perm, dia):
                print("Solved", count)
                return count
            continue
            # print(len(perm))
            state = [0]*len(dia)
            #print("perm:", perm, state)
            for p in perm:
                for b in p:
                    #print(state, b)
                    state[b] += 1
                    #print("=>", state)
                    if state == list(dia):
                        print("Solved", count, state)
                        solved = True
                        print("final for line", count, "(max:", max(dia),")")
                        return count
                        break
                if solved:
                    break
            if solved:
                break
    print("final for line", count, "(max:", max(dia),")")
    return count

def btns2list(btns, length):
    # pp(btns)
    r = ()
    for btn in btns:
        a = ()
        e = btn[1:-1].split(',')
        #print(e)
        for i in e:
            a += (int(i),)
        r += (a,)
    return r

def req2list(line):
    r = ()
    for i in line:
        r += (int(i),)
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
        js = line.find("{")
        je = line.find("}")
        req = req2list((line[js+1:je]).split(','))
        btns = btns2list(line[de+2:js-1].split(), len(req))
        print("req:", req, "btns:",btns)
        #if diabin in btns:
        #    print("Quickly solved")
        #    password += 1
        #else:
        state = [0]*len(req)
        
        #greatest_common_divisor(req)
        #cmin = 0
        #cmin = try_line_count(state, req, btns, 0, 99)
        cmin = perm_for_line(req, btns)
        #cmin = perm_for_line(tuple(btns), dia, line)
        password += cmin
        #break
        i+=1

    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 33)




if __name__ == "__main__":
    main()

