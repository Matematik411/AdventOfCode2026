import sys
import heapq
from utils.helpers import *

def parse(data):
    rooms = {}

    full_room = []
    current_room = []

    for row in data:
        if "Room" in row:
            name = row[-3]
            continue

        if row == "":
            if current_room:
                full_room.append(current_room)
                current_room = []
            else:
                rooms[name] = full_room
                full_room = []

        else:
            current_room.append(row)

    full_room.append(current_room)
    rooms[name] = full_room

    return rooms


def move_mundane(room, start):
    h, w = len(room), len(room[0])

    locations = [(start[0], start[1], 0)]
    visited = {}

    while locations:
        y, x, steps = locations.pop(0)
        if (y, x) in visited:
            continue
        visited[(y, x)] = steps


        for dy, dx in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            ny, nx = y + dy, x + dx
            if ny >= 0 and nx >= 0 and ny < h and nx < w and room[ny][nx] != "#":
                locations.append((ny, nx, steps + 1))

    return visited 


def door_table(room):
    h, w = len(room), len(room[0])
    doors = {
        "L": (h//2, 0),
        "R": (h//2, w-1),
        "U": (0, w//2),
        "D": (h-1, w//2),
    }

    door_steps = {}
    for door, (y, x) in doors.items():
        from_door = move_mundane(room, (y, x))
        door_steps[door] = [
            (other_door, from_door[doors[other_door]])
            for other_door in doors
            if other_door != door and doors[other_door] in from_door
        ]

    return door_steps


STEP_OUT = {"L": (0, -1, "R"), "R": (0, 1, "L"), "U": (-1, 0, "D"), "D": (1, 0, "U")}


def next_level(rooms, tables):
    new_tables = {}

    for name, room in rooms.items():

        # take recursive map now
        grid = room[0]  
        h, w = len(grid), len(grid[0])
        doors = {
            "L": (h//2, 0), 
            "R": (h//2, w-1),
            "U": (0, w//2), 
            "D": (h-1, w//2)
        }

        door_steps = {}
        for door, (start_y, start_x) in doors.items():
            # Dijkstra 
            queue = [(0, start_y, start_x, door)]
            best = {}
            
            while queue:
                cost, y, x, d = heapq.heappop(queue)
                if (y, x, d) in best:
                    continue
                best[(y, x, d)] = cost

                # move inside the sub-room to another of its doors
                for other, c in tables[grid[y][x]][d]:
                    heapq.heappush(queue, (cost + c, y, x, other))

                # step out to neighbor room
                dy, dx, arrive = STEP_OUT[d]
                ny, nx = y + dy, x + dx
                if 0 <= ny < h and 0 <= nx < w:
                    heapq.heappush(queue, (cost + 1, ny, nx, arrive))

            # fill door_steps
            door_steps[door] = [
                (other, best[(oy, ox, other)])
                for other, (oy, ox) in doors.items()
                if other != door and (oy, ox, other) in best
            ]

        new_tables[name] = door_steps
    return new_tables


def sol1(rooms):

    mundane_tables = {}

    # mundane tables
    for room_name, room in rooms.items():
        mundane_tables[room_name] = door_table(room[1])

    all_tables = [mundane_tables]

    # recursive moves
    R = 9
    for _ in range(1, R + 1):
        all_tables.append(next_level(rooms, all_tables[-1]))


    return all_tables[-1]["T"]["L"][0][1]


def sol2():

    return "Merry Christmas and a Happy New Year 2027!"


if __name__ == "__main__":
    file = sys.stdin.read().split("\n")
    if file[-1] == "":
        file.pop()

    parsed = parse(file)

    # part1
    s1 = sol1(parsed)

    # part2
    s2 = sol2()
    print(f"Part one: {s1}")
    print(f"Part two: {s2}")
