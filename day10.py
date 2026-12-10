import sys
import heapq
from utils.helpers import *

def find_paths(map):
    starts = []
    for x, e in enumerate(map[1]):
        if e == "@":
            starts.append((x, 1, 0))

    total_steps = 0
    for start in starts:

        locations = [start]
        visited = set()
        while locations:
            x, y, steps = locations.pop(0)
            if (x, y) in visited:
                continue
            visited.add((x, y))

            if map[y][x] == "S":
                total_steps += steps
                break

            for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                nx, ny = x + dx, y + dy
                if map[ny][nx] != "#":
                    locations.append((nx, ny, steps + 1))
    
    return total_steps

# -------------- part 2 -----------------   

def neg_sum_coords(points):
    return -(sum(p[0] for p in points) + sum(p[1] for p in points))

def move_locations(map, locations, dx, dy):
    return tuple(
        (x + dx, y + dy) if map[y + dy][x + dx] != "#" else (x, y)
        for x, y in locations)

def find_broadcast_path(map):
    starts = []
    for x, e in enumerate(map[1]):
        if e == "@":
            starts.append((x, 1))
    starts = tuple(starts)

    # do A* idea, but much simpler
    # was increasing factor before the steps in the pq criterium, until
    # the numbers settled
    pq = []
    heapq.heappush(pq, (neg_sum_coords(starts), starts, 0))
    visited = set()

    while pq:
        _, locations, steps = heapq.heappop(pq)
        if locations in visited:
            continue
        visited.add(locations)

        if all(map[y][x] == "S" for x, y in locations):
            return steps

        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            new_locations = move_locations(map, locations, dx, dy)
            if new_locations not in visited:
                heapq.heappush(pq, (neg_sum_coords(new_locations) + 10 * steps, new_locations, steps + 1))

    return -1

def sol1(maps):
    result = 1
    for map in maps:
        result *= find_paths(map)
    return result


def sol2(maps):
    result = 1
    for map in maps:
        result *= find_broadcast_path(map)
    return result


if __name__ == "__main__":
    file = sys.stdin.read().split("\n")
    if file[-1] == "":
        file.pop()

    maps = []
    map = []
    for line in file:
        if line == "":
            maps.append(map)
            map = []
        else:
            map.append(line)
    maps.append(map)


    # part1
    s1 = sol1(maps)

    # part2
    s2 = sol2(maps)
    print(f"Part one: {s1}")
    print(f"Part two: {s2}")
