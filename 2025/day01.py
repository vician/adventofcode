import os

def main():
    # Your code here
    print("Hello, World!")
    with open('day01-final.txt') as fp:
        lines = fp.read().splitlines()
        print("loaded", len(lines))
        #for line in fp:
        #    print(line)

    i = 50
    passd = 0

    for line in lines:
        # print(line)
        old = i
        number = int(line[1:])
        # print(number)
        print(old, "->", line)
        if line[0] == 'R':
            i += number
            # print('right')
        elif line[0] == 'L':
            i -= number
        else:
            print("ERROR!")
            os.exit(1)

        rotation = False
        while i > 99:
            i -= 100
        while i < 0:
            i += 100

        if i == 0:
            passd += 1
            print(old, "->", line, "=>", i, "++", passd)



    print("Finished on position:", i)
    print("Password: ", passd)




if __name__ == "__main__":
    main()

