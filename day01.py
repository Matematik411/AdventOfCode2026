import sys
from utils.helpers import *


def sol1(data):
    appearances = {}

    for line in data:
        k = int(line)
        if k in appearances:
            appearances[k] += 1
        else:
            appearances[k] = 1

    app_items = list(appearances.items())
    sorted_app_items = sorted(app_items, key=lambda x: x[1], reverse=True)

    product = 1
    for x in sorted_app_items[:3]:
        product *= x[0]

    return product


def sol2(data):
    appearances = {}

    for line in data:
        k = int(line)
        if k in appearances:
            appearances[k] += 1
        else:
            appearances[k] = 1

    app_items = list(appearances.items())
    sorted_app_items = sorted(app_items, key=lambda x: x[1])

    product = 1
    for x in sorted_app_items[:3]:
        product *= x[0]

    return product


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
