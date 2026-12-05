with open("in.txt", "r") as f:
    forest = f.read().splitlines()

def create_corners(x, y, d, skew=0):
    # tr, bl, br
    return [(x+d, y+skew), (x-skew, y+d), (x+d-skew, y+d+skew)]

def test_corners(corners):
    try:
        for x,y in corners:
            if x < 0 or y < 0:
                return "INVALID"
            if forest[x][y] != "#":
                return "NOT SQUARE"
        
        return "SQUARE"
    except Exception:
        return "INVALID"


def count_squares(i,j):
    count = 0
    d = 1
    corners = create_corners(i,j,d)
    while test_corners(corners) != "INVALID":
        skew = 0
        corners = create_corners(i, j, d, skew)
        while (status := test_corners(corners)) != "INVALID":
            if status == "SQUARE": 
                count += 1
            skew += 1
            corners = create_corners(i, j, d, skew)

        d += 1
        corners = create_corners(i,j,d)

    return count

sq_count = 0
for i, row in enumerate(forest):
    for j, char in enumerate(row):
        if char == "#":
            sq_count += count_squares(i,j)

print(sq_count)