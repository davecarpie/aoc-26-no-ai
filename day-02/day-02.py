# pre compute jump length
from itertools import product

colors = "roygbv"

color_idx = {}
for i, c in enumerate(colors):
    color_idx[c] = i

dists = {}

for origin, dest in product(colors, colors):
    o_idx = color_idx[origin]
    d_idx = color_idx[dest]

    if d_idx <= o_idx:
        d_idx += 6

    dists[(origin, dest)] = d_idx - o_idx


# Read program

with open("in.txt", "r") as f:
    prog = f.read()


curr = "r"
travelled = 0

for next in prog:
    trip_dist = dists[(curr, next)]
    travelled += trip_dist

    curr = next

print(travelled)


