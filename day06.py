import sys
from collections import defaultdict
from utils.helpers import *

def make_dict(data):
    dict = defaultdict(set)
    for row in data:
        from_, tos_ = row.split("-")
        for to_ in tos_.split(","):
            dict[int(from_)].add(int(to_))
            dict[int(to_)].add(int(from_))
    return dict

def sol1(data_dict):
    # corners: 195, 355, 146, 1254
    
    # do bfs from all corners at the same time
    distances = {}
    state = [(195, 0), (355, 0), (146, 0), (1254, 0)]    
    while state:
        c = state.pop(0)
        if c[0] in distances:
            continue
        distances[c[0]] = c[1]
        for n in data_dict[c[0]]:
            state.append((n, c[1] + 1))

    # print distances in increasing order 
    return sorted(distances.items(), key=lambda x: x[1])[-1]



def sol2(data):
    distances = {}
    # state = [(195, 0), (355, 0), (146, 0), (1254, 0)]    
    state = [(146, 0)]    
    while state:
        c = state.pop(0)
        if c[0] in distances:
            continue
        distances[c[0]] = c[1]
        for n in data_dict[c[0]]:
            state.append((n, c[1] + 1))
    print(distances[2026])

    # i do some drawing counting with the above bfss
    # to get following orientation of the grid
    # topleft is NOT (0,0)
    # 1254 --- 195
    # |      1  |
    # |         |
    # 146 ---- 355

    # a = 40
    # 1254: (x, y) .... dist to 1: 31
    # 195: (x+40, y) .. dist to 1: 17
    # 146: (x, y+40) .. dist to 1: 63
    # 1: (47,30)=(x0,y0)[inside the square]
    # 31+17= 48=a+2*y0 -> y0 = 4
    # 31+63= 94=a+2*x0 -> x0 = 27
    # ----> (x, y) = (20, 26)


    # now do the same with 2026
    # 1254: (20, 26) .... dist to 2026: 50
    # 195: (60, 26) ..... dist to 2026: 42
    # 146: (20, 66) ..... dist to 2026: 38
    # 50+42= 92=a+2*y0 -> y0 = 26
    # 50+38= 88=a+2*x0 -> x0 = 24
    # ----> (x0, y0) = (24, 26)
    # ----> (X,Y) = (44, 52)

    return 44,52


if __name__ == "__main__":
    file = sys.stdin.read().split("\n")
    if file[-1] == "":
        file.pop()

    data_dict = make_dict(file)

    # part1
    s1 = sol1(data_dict)

    # part2
    s2 = sol2(file)
    print(f"Part one: {s1}")
    print(f"Part two: {s2}")
