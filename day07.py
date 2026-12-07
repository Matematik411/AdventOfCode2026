from collections import defaultdict
import sys
import re
import numpy as np
from utils.helpers import *

# GM is at 11599,16553
# PRFKC is -295,-90 from NFSTTK
# WQCMSM is between NNQCB and RGMBC
def create_locations(data):
    locations = {}

    at_regex = r"(.+) is at (.+),(.+)"
    from_regex = r"(.+) is between (.+) and (.+)"
    between_regex = r"(.+) is (.+),(.+) from (.+)"

    for line in data:
        if "is at" in line:
            m = re.match(at_regex, line)
            name, x, y = m.groups()
            locations[name] = ("at", int(x), int(y))
        elif "is between" in line:
            m = re.match(from_regex, line)
            name, loc1, loc2 = m.groups()
            locations[name] = ("between", loc1, loc2)
        elif " from " in line:
            m = re.match(between_regex, line)
            name, v1, v2, p = m.groups()
            locations[name] = ("from", int(v1), int(v2), p)

    return locations

def find_coordinates(locations, name):
    if name not in locations:
        return None

    loc = locations[name]
    if loc[0] == "at":
        return (loc[1], loc[2])
    elif loc[0] == "between":
        c1 = find_coordinates(locations, loc[1])
        c2 = find_coordinates(locations, loc[2])
        if c1 is None or c2 is None:
            return None
        return ((c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2)
    elif loc[0] == "from":
        p_coords = find_coordinates(locations, loc[3])
        if p_coords is None:
            return None
        return (p_coords[0] + loc[1], p_coords[1] + loc[2])


def sol1(loc_dict):
    target = "SHOVEL"

    return find_coordinates(loc_dict, target)

#  ------------------------
def create_equations(data):
    equations = []
    # for 2A + B = 10
    # equation of form ({A: 2, B: 1}, 10)


    for line in data:
        if " is at " in line:
            m = re.match(r"(\w+) is at (-?\d+),(-?\d+)", line)
            name, x, y = m.groups()
            equations.append(({f"{name}_x": 1}, int(x)))
            equations.append(({f"{name}_y": 1}, int(y)))

        elif " is between " in line:
            m = re.match(r"(\w+) is between (\w+) and (\w+)", line)
            name, a, b = m.groups()
            equations.append(({f"{name}_x": 2, f"{a}_x": -1, f"{b}_x": -1}, 0))
            equations.append(({f"{name}_y": 2, f"{a}_y": -1, f"{b}_y": -1}, 0))

        elif " from " in line:
            m = re.match(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line)
            name, dx, dy, p = m.groups()
            equations.append(({f"{name}_x": 1, f"{p}_x": -1}, int(dx)))
            equations.append(({f"{name}_y": 1, f"{p}_y": -1}, int(dy)))

    return equations


def solve_system(equations):
    variables = sorted({v for eq, _ in equations for v in eq})
    index = {v: i for i, v in enumerate(variables)}

    # create one large matrix A and vector b
    A = np.zeros((len(equations), len(variables)))
    b = np.zeros(len(equations))
    for row, (eq, rhs) in enumerate(equations):
        for v, coef in eq.items():
            A[row, index[v]] += coef
        b[row] = rhs

    solution = np.linalg.lstsq(A, b)[0]
    return {v: solution[index[v]] for v in variables}


def sol2(data):
    values = solve_system(create_equations(data))

    return values["X_x"], values["X_y"]


if __name__ == "__main__":
    file = sys.stdin.read().split("\n")
    if file[-1] == "":
        file.pop()

    locations = create_locations(file)


    # part1
    s1 = sol1(locations)

    # part2
    s2 = sol2(file)
    print(f"Part one: {s1}")
    print(f"Part two: {round(s2[0])},{round(s2[1])}")
