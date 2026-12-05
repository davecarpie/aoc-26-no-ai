with open("in.txt", "r") as f:
    forest = f.read().splitlines()

def count_squares(i,j):
    count = 0
    i_curr = i + 1
    j_curr = j + 1
    while i_curr < len(forest) and j_curr < len(forest[i_curr]):
        corners = [(i_curr, j), (i, j_curr), (i_curr, j_curr)]
        if all(forest[x][y] == "#" for x,y in corners):
            count += 1
        i_curr += 1
        j_curr += 1

    return count

sq_count = 0
for i, row in enumerate(forest):
    for j, char in enumerate(row):
        if char == "#":
            sq_count += count_squares(i,j)

print(sq_count)