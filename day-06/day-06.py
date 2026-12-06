from collections import defaultdict
import re
import math

import numpy as np

d = defaultdict(list)

with open("in.txt", "r") as f:
    lines = f.read().splitlines()

line_regex = re.compile(r"(\d+)-(.*)")
for line in lines:
    match_group = re.match(line_regex, line)
    origin, dests = match_group.group(1), match_group.group(2).split(",")
    for dest in dests:
        d[origin].append(dest)
        d[dest].append(origin)

def dump_grid(grid):
    for line in grid:
        print(line)

grid_size = int(math.sqrt(len(d)))

def create_grid(d):
    corners = [o for o,d in d.items() if len(d) == 2]
    edges = [o for o,d in d.items() if len(d) == 3]

    # Seed grid
    grid = [["."] *  grid_size for _ in range(grid_size)]
    grid[0][0] = corners[0]
    seen = set()
    seen.add(grid[0][0])

    # Fill first row
    for i in range(grid_size):
        for j in range(grid_size):
            # Top left is prefilled, skip it
            if i == 0 and j == 0:
                continue
            # If top row look left, otherwise look up
            prev = grid[i][j-1] if i == 0 else grid[i-1][j]
            # Need to have a corner or edge in top row
            new = next((x for x in d[prev] if x not in seen and (i != 0 or x in corners or x in edges)), None)
                
            if not new:
                dump_grid(grid)
                raise Exception(f"i={i}, j={j}")

            grid[i][j] = new
            seen.add(new)

    return grid
        
grid = create_grid(d)

print(f"Center element is: {grid[grid_size//2][grid_size//2]}")

def offset(p1, p2):
    return p1 - p2

# We flip these manually bc we index y,x but are given as x,y
pos_1 = np.array([30,47])
pos_2 = np.array([59,29])
pos_3 = np.array([35,56])

pos_2_offset = offset(pos_1, pos_2)
pos_3_offset = offset(pos_1, pos_3)

def rotate_90(grid):
    return [list(row) for row in zip(*grid[::-1])]

def flip_grid(grid):
    return [row[::-1] for row in grid]

def locations(grid):
    d = {}
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            d[grid[i][j]] = np.array([i,j])
    return d

def orientations(grid):
    for i in range(3):
        yield grid
        grid = rotate_90(grid)

    grid = flip_grid(grid)

    for i in range(3):
        yield grid
        grid = rotate_90(grid)


def write_to_csv(orientation):
    with open("out.csv", "w") as f:
        for line in orientation:
            f.write(",".join(line))
            f.write("\n")

to_find = '2026'

for orientation in orientations(grid):
    locs = locations(orientation)
    if np.array_equal(offset(locs['1'], locs['2']),offset(pos_1, pos_2)) and \
        np.array_equal(offset(locs['1'], locs['3']), offset(pos_1, pos_3)):
        
        offset_of_to_find = offset(locs[to_find], locs['1'])
        pos_to_find = pos_1 + offset_of_to_find

        # reverse bc of x and y
        print(f"Location of {to_find} is {pos_to_find[1]},{pos_to_find[0]}")
        break

