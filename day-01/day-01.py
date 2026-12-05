from collections import Counter
import math

with open('in.txt') as f:
    nums = [int(x) for x in f.readlines()]

ans = math.prod([x for x,y in Counter(nums).most_common(3)])

print(ans)
