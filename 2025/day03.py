#!/usr/bin/python3

import os

def largest_joltage(line):
    joltage = 0
    for i1 in range(0, len(line)):
        j1 = line[i1]
        for i2 in range(i1+1, len(line)):
            j2 = line[i2]
            for i3 in range(i2+1, len(line)):
                j3 = line[i3]
                for i4 in range(i3+1, len(line)):
                    j4 = line[i4]
                    for i5 in range(i4+1, len(line)):
                        j5 = line[i5]
                        for i5 in range(i4+1, len(line)):
                            j5 = line[i5]
                            for i6 in range(i5+1, len(line)):
                                j6 = line[i6]
                                for i7 in range(i6+1, len(line)):
                                    j7 = line[i7]
                                    for i8 in range(i7+1, len(line)):
                                        j8 = line[i8]
                                        for i9 in range(i8+1, len(line)):
                                            j9 = line[i9]
                                            for i10 in range(i9+1, len(line)):
                                                j10 = line[i10]
                                                for i11 in range(i10+1, len(line)):
                                                    j11 = line[i11]
                                                    for i12 in range(i11+1, len(line)):
                                                        j12 = line[i12]
                                                        #print("*", i1, i2, j1, j2, j1+j2)
                                                        if joltage < int(j1+j2+j3+j4+j5+j6+j7+j8+j9+j10+j11+j12):
                                                            joltage = int(j1+j2+j3+j4+j5+j6+j7+j8+j9+j10+j11+j12)
                                                            #print("-", joltage)
    print("=", joltage)
    return joltage

def main():
    # Your code here
    print("Hello, World!")
    file = 'day03-final.txt'
    if 'EXAMPLE' in os.environ:
        print("Example file")
        file = 'day03-example.txt'
    if 'KNOWN' in os.environ:
        print("Known file")
        file = 'day03-input.txt'
    with open(file) as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))

    password = 0
    for line in lines:
        line = line.strip()
        print(line)
        password += largest_joltage(line)



    print("Password: ", password)

    if 'EXAMPLE' in os.environ:
        print("Is password correct?", password == 3121910778619)




if __name__ == "__main__":
    main()

