barcode = "??bg?v??"

def find_shortest(barcode, i = None):
    barcode = barcode.strip("?")

    if len(barcode) == 0:
        return 1

    curr_length = 1
    while curr_length <= len(barcode):
        pattern = list("." * curr_length)
        bad_break = False
        for i, char in enumerate(barcode):
            pattern_idx = i % curr_length
            if char == "?": continue
            if pattern[pattern_idx] == ".":
                pattern[pattern_idx] = char
                continue
            if char == pattern[pattern_idx]: continue
            else:
                bad_break = True
                break
            
        if not bad_break:
            return curr_length

        curr_length += 1

    raise ValueError("Oh no", barcode, f"Line {i}")


with open("in.txt", "r") as f:
    lines = f.read().splitlines()

print(sum(find_shortest(x, i) for i, x in enumerate(lines)))

