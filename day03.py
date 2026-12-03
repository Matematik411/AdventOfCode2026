import sys
from utils.helpers import *


def sol1(data):
    h = len(data)
    w = len(data[0])

    squares = 0

    for j, r in enumerate(data):
        for i, e in enumerate(r):

            if e == '#':
                for s in range(1, min(h-j, w-i)):
                    if data[j][i+s] == '#' and data[j+s][i] == '#' and data[j+s][i+s] == '#':
                        squares += 1

    return squares


def sol2(data):
    points = set()
    for j, r in enumerate(data):
        for i, e in enumerate(r):
            if e == '#':
                points.add((j, i))

    squares = 0
    for p in points:
        for q in points:

            v = (q[0] - p[0], q[1] - p[1])
            if v[0] < 0 or v[1] <= 0:
                continue

            # p+v, q+v
            r1 = (p[0]-v[1], p[1]+v[0])
            r2 = (q[0]-v[1], q[1]+v[0])


            if (r1 in points) and (r2 in points):
                squares += 1        

    return squares


if __name__ == "__main__":
    file = sys.stdin.read().split("\n")
    if file[-1] == "":
        file.pop()

    # part1
    s1 = sol1(file)

    # part2
    s2 = sol2(file)
    print(f"Part one: {s1}")
    print(f"Part two: {s2}")
