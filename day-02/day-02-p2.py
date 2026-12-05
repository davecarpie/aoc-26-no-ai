# pre compute jump length
from itertools import product
from collections import Counter

colors = "roygbv"

color_idx = {}
for i, c in enumerate(colors):
    color_idx[c] = i

dists = {(o, d): (j-i)%6 or 6 for (i, o), (j, d) in product(enumerate(colors), enumerate(colors))}

with open("in.txt", "r") as f:
    prog = f.read()

sorted_prog = sorted(prog, key=lambda x: "rvbgyo".index(x))

curr, travelled = "r", 0
for next in sorted_prog:
    travelled += dists[(curr, next)]
    curr = next

print(travelled)


