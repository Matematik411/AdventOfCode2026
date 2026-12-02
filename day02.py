import sys
from utils.helpers import *


def sol1(ground, program):
    current_pos = 0
    moves = 0

    for step in program:
        moving = ground[step] - current_pos
        if moving <= 0:
            moving += 6
        # this is the same as
        # moving = (ground[step] - current_pos - 1) % 6 + 1

        moves += moving
        current_pos = ground[step]


    return moves


def sol2(ground, program):
    counts = {c: 0 for c in ground}
    for step in program:
        counts[step] += 1
    # I have all colors

    return len(program) * 6 - 5


if __name__ == "__main__":
    file = sys.stdin.read().split("\n")
    if file[-1] == "":
        file.pop()


    pattern = "roygbv"
    pattern = {c: i     for i, c in enumerate(pattern)}


    # part1
    s1 = sol1(pattern, file[0])

    # part2
    s2 = sol2(pattern, file[0])
    print(f"Part one: {s1}")
    print(f"Part two: {s2}")
