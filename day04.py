import sys
from utils.helpers import *


def sol1(data):
    total_instructions = 0


    for barcode in data:

        for p in range(1, len(barcode) + 1):
            colors = [None for _ in range(p)]
            possible = False

            for i, c in enumerate(barcode):   
                if c == '?' and i == len(barcode) - 1:
                    possible = True
                    break
                if c == '?':
                    continue

                j = i % p
                if colors[j] == None:
                    colors[j] = c
                elif colors[j] != c:
                    break

                if i == len(barcode) - 1:
                    possible = True

            if possible:
                total_instructions += p
                break

    return total_instructions

# do the same..
def sol2(data):
    big_one = "".join(data)

    for p in range(1, len(big_one) + 1):
        colors = [None for _ in range(p)]
        possible = False

        for i, c in enumerate(big_one):
            if c == '?' and i == len(big_one) - 1:
                possible = True
                break   
            if c == '?':
                continue

            j = i % p
            if colors[j] == None:
                colors[j] = c
            elif colors[j] != c:
                break

            if i == len(big_one) - 1:
                possible = True


        if possible:
            return p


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
