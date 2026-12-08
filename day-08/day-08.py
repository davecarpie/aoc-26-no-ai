from collections import defaultdict
import math

LONGER = 100000000000000

with open("in.txt", "r") as f:
    lines = f.read().splitlines()

seed = lines[0].split()[-1]
start = int(lines[1].split()[-1]) + LONGER
length = int(lines[2].split()[-1])

def reverse_triangular(r):
    n = (-1 + math.sqrt(8*r + 1)) / 2
    return n

def triangular(n):
    return n * (n+1)/2


def get_letter(goal):
    while goal >= len(seed):
        goal -= len(seed)
        row = math.floor(reverse_triangular(goal))
        first_in_row = triangular(row)
        offset = goal - first_in_row
        
        def get_row_start(row_n):
            if row_n == 0:
                return 0
            if row_n == 1:
                return 2
            return 2 * (row_n)

        row_start = get_row_start(row)
        goal = row_start - offset

    return seed[int(goal)]

s = ""
for i in range(length):
    s += get_letter(start+i-1)

print(s)
