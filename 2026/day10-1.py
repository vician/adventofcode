from typing import Any


import os
import sys

def robot_go(x, y, values, path_length, past):
    # Output the current position and path length
    if x < 0 or y < 0:
        return float("inf")
    if x >= len(values):
        return float("inf")
    if y >= len(values[x]):
        return float("inf")
    if values[x][y] == "#":
        return float("inf")
    # Check if this position has been visited with a shorter path length
    if (x, y) in past and past[(x, y)] <= path_length:
        return float("inf")
    # Mark this position as visited with the current path length
    if values[x][y] == "S":
        print("found shelter", path_length)
        return path_length
    past[(x, y)] = path_length
    return min(
        robot_go(x + 1, y, values, path_length + 1, past),
        robot_go(x - 1, y, values, path_length + 1, past),
        robot_go(x, y + 1, values, path_length + 1, past),
        robot_go(x, y - 1, values, path_length + 1, past)
    )

def do_robot(x, y, values):
    print("robot", x, y)
    assert values[x][y] == "@"
    past = {}
    path_length = robot_go(x, y, values, 0, past)
    return path_length


def parse(filename, result=None):
    values = []
    print(filename)
    robots = []
    sum = 0
    with open(filename, encoding="utf-8") as file:
        #values = [[x for x in line.split()] for line in file]
        for x, line in enumerate(file):
            if line.strip() == "":
                print("END OF THE AREA", x)
            # find all the robots
            start = 0
            while (index := line.find("@", start)) != -1:
                robots.append((x, index))
                start = index + 1

            values.append(list(line.strip()))

    print("robots:", robots)

    count = 0
    for robot in robots:
        count += do_robot(robot[0], robot[1], values)

    print("result", filename, count)
    if result is not None:
        assert count == result

def main():
    # Your code herea
    print("Hello, World!")
    parse("day10-1e1.txt", 28)
    parse("day10-1e2.txt", 36)
    parse("day10-1e3.txt", 48)
    parse("day10-1e.txt", 48384)
    return
    parse("day03-1e2.txt", 1)
    parse("day03-1e3.txt", 1)
    parse("day03-1e4.txt", 1)

    parse("day03-1e5.txt", 2)
    parse("day03-1e6.txt", 2)
    parse("day03-1e7.txt", 2)
    parse("day03-1e8.txt", 2)

    parse("day03-1e9.txt", 5)
    parse("day03-1e10.txt", 30)
    
    parse("day03-1.txt")


if __name__ == "__main__":
    main()

