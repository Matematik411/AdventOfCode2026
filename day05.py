import sys
from utils.helpers import *



def action(n, op):
    if op[0] == "/":
        return n // int(op[1:])
    elif op[0] == "*":
        return n * int(op[1:])
    elif op == "bksp":
        return n // 10
    elif op == "oct":
        return int(oct(n)[2:])
    elif "->" in op:
        a, b = op.split("->")
        return int(str(n).replace(a, b))
    else:
        return int(str(n) + op)


def sol1(ops):
    possible = set()
    for op1 in ops:
        for op2 in ops:
            for op3 in ops:
                n = 0
                n = action(n, op1)
                n = action(n, op2)
                n = action(n, op3)
                possible.add(n)
    

    sum = 0
    for n in possible:
        sum += n

    return len(possible), sum


def sol2(ops):
    possible = set()
    possible.add(0)
    states = set()
    states.add(0)

    while states:
        c = states.pop()
        for op in ops:
            n = action(c, op)
            if n not in possible and n < 10000:
                possible.add(n)
                states.add(n)

    sum = 0
    for n in possible:
        sum += n

    return len(possible), sum


if __name__ == "__main__":
    file = sys.stdin.read().split("\n")
    if file[-1] == "":
        file.pop()

    ops = [item[1:-1] for item in file[0].split()]

    # part1
    s1 = sol1(ops)

    # part2
    s2 = sol2(ops)
    print(f"Part one: {s1}")
    print(f"Part two: {s2}")
