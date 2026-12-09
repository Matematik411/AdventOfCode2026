from enum import Enum
import sys
from utils.helpers import *

class Direction(Enum):
    UP = "U"
    DOWN = "D"
    LEFT = "L"
    RIGHT = "R"

steps = {
    Direction.UP: (0, -1),
    Direction.DOWN: (0, 1),
    Direction.LEFT: (-1, 0),
    Direction.RIGHT: (1, 0),
}

track_list = ["|", "-", "F", "7", "J", "L"]

tracks = {
    "|": {Direction.UP, Direction.DOWN},
    "-": {Direction.LEFT, Direction.RIGHT},
    "F": {Direction.DOWN, Direction.RIGHT},
    "7": {Direction.DOWN, Direction.LEFT},
    "J": {Direction.UP, Direction.LEFT},
    "L": {Direction.UP, Direction.RIGHT},
    (Direction.UP, Direction.DOWN): "|",
    (Direction.LEFT, Direction.RIGHT): "-",
    (Direction.DOWN, Direction.RIGHT): "F",
    (Direction.DOWN, Direction.LEFT): "7",
    (Direction.UP, Direction.LEFT): "J",
    (Direction.UP, Direction.RIGHT): "L"
}

prices = {
    ".": 0,
    "#": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

def opposite_direction(direction):
    if direction == Direction.UP:
        return Direction.DOWN
    elif direction == Direction.DOWN:
        return Direction.UP
    elif direction == Direction.LEFT:
        return Direction.RIGHT
    elif direction == Direction.RIGHT:
        return Direction.LEFT

def get_tile(board, h, w, x, y):
    if x < 0 or x >= w or y < 0 or y >= h:
        return "#"
    return board[y][x]

def can_be_determined(board, h, w, x, y):
    if get_tile(board, h, w, x, y) != ".":
        return board[y][x]


    open_directions = []
    forced_directions = []
    for direction in Direction:
        dx, dy = 0, 0
        if direction == Direction.UP:
            dy = -1
        elif direction == Direction.DOWN:
            dy = 1
        elif direction == Direction.LEFT:
            dx = -1
        elif direction == Direction.RIGHT:
            dx = 1

        neighbor_tile = get_tile(board, h, w, x + dx, y + dy)
        if neighbor_tile != "#":
            if neighbor_tile == ".":
                open_directions.append(direction)
            elif opposite_direction(direction) in tracks[neighbor_tile]:
                forced_directions.append(direction)

    if tuple(forced_directions) in tracks:
        return tracks[tuple(forced_directions)]

    # otherwise forced + open need to be exactly one of the track types
    open_directions += forced_directions
    open_directions.sort(key=list(Direction).index)
    if tuple(open_directions) in tracks:
        return tracks[tuple(open_directions)]
    
    return board[y][x]

def build_new(board):
    h, w = len(board), len(board[0])
    new_board = []
    for y in range(h):
        new_row = ""
        for x in range(w):
            new_row += can_be_determined(board, h, w, x, y)
        new_board.append(new_row)
    return new_board

def board_price(board):
    total_price = 0
    for j in range(len(board)):
        for i in range(len(board[0])):
            tile = board[j][i]
            if tile in prices:
                total_price += prices[tile] * (1 + j + i * 1000)

    return total_price

def sol1(board):

    while True:
        new_board = build_new(board)
        if new_board == board:
            break
        board = new_board


    total_price = board_price(board)

    return board, total_price

# I do branch and cut for 2nd part :)


def possible_pieces(board, h, w, x, y):

    open_directions = []
    forced_directions = []
    for direction in Direction:
        dx, dy = 0, 0
        if direction == Direction.UP:
            dy = -1
        elif direction == Direction.DOWN:
            dy = 1
        elif direction == Direction.LEFT:
            dx = -1
        elif direction == Direction.RIGHT:
            dx = 1

        neighbor_tile = get_tile(board, h, w, x + dx, y + dy)
        if neighbor_tile != "#":
            if neighbor_tile == ".":
                open_directions.append(direction)
            elif opposite_direction(direction) in tracks[neighbor_tile]:
                forced_directions.append(direction)

    possible_pieces = []
    for track in track_list:
        track_directions = tracks[track]
        able = True

        for direction in forced_directions:
            if direction not in track_directions:
                able = False
                break
        for direction in track_directions:
            if direction not in open_directions + forced_directions:
                able = False
                break

        if able:
            possible_pieces.append(track)

    return possible_pieces

def next_cell(board, h, w):
    empty = {}

    for y in range(h):
        for x in range(w):

            if board[y][x] == ".":
                possible = possible_pieces(board, h, w, x, y)
                if len(possible) == 0:
                    return (x, y), []
                empty[(x, y)] = possible

    if empty == {}:
        return None, None
    
    return min(empty.items(), key=lambda x: len(x[1]))

def loop_len(board, h, w, x, y):
    cx, cy = x, y
    came_from = None
    length = 0
    while True:
        direction = next(d for d in tracks[board[cy][cx]] if d != came_from)
        dx, dy = steps[direction]
        cx, cy = cx + dx, cy + dy
        came_from = opposite_direction(direction)
        length += 1

        if (cx, cy) == (x, y):
            return length
        if get_tile(board, h, w, cx, cy) not in track_list:
            return None

def branch_and_cut(board, h, w, loop_max_len):

    result = next_cell(board, h, w)
    if result[1] is None:
        total_price = board_price(board)
        return total_price

    (x, y), possible = result
    for piece in possible:
        board[y][x] = piece
        new_loop = loop_len(board, h, w, x, y)
        if new_loop is not None and new_loop < loop_max_len:
            board[y][x] = "."
            continue
        total_price = branch_and_cut(board, h, w, loop_max_len)
        if total_price is not None:
            return total_price
        board[y][x] = "."

    return None


def sol2(board):
    nr_of_hashes = sum(row.count("#") for row in board)

    price = branch_and_cut(board, len(board), len(board[0]), len(board) * len(board[0]) - nr_of_hashes)

    return price


if __name__ == "__main__":
    sys.setrecursionlimit(10000)  # one recursion level per '.', input has ~1800 
    file = sys.stdin.read().split("\n")
    if file[-1] == "":
        file.pop()

    # part1
    partly_filled, s1 = sol1(file)

    partly_filled = [list(row) for row in partly_filled]

    # part2
    s2 = sol2(partly_filled)
    print(f"Part one: {s1}")
    print(f"Part two: {s2}")
