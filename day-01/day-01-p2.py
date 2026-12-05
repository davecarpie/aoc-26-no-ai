from collections import Counter
import math

with open('in.txt') as f:
    nums = [int(x) for x in f.readlines()]

three_least_common = Counter(nums).most_common()[-3:]
ans = math.prod([x for x,y in three_least_common])

print(ans)
