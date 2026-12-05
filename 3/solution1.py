def solve():
    # read input
    array = []
    with open("input.txt", "r") as f:
        for line in f:
            array.append(list(line.strip()))

    print(array)

    total_squares = 0

    num_rows = len(array)
    num_cols = len(array[0])

    xs = []
    ys = []

    for upper_x in range(num_cols):
        for upper_y in range(num_rows):
            # for each cell, get X and Y #s
            upper_left = (upper_x, upper_y)
            print("current upper left:")
            print(upper_left)
            
            # continue if upper left is a hash
            if is_hash(array[upper_x][upper_y]):
                for i in range(upper_x + 1, num_cols):
                    print("row i: ")
                    print(i)
                    # get all hashes to the right of upper left
                    # in the current row (UR)
                    if (is_hash(array[i][upper_y])):
                        xs.append(i)

                print("xs:")
                print(xs)

                for x in xs:
                    side_length: int = x - upper_x
                    print(f"side length: {side_length}")
                    print(f"checking square: UL {(upper_x, upper_y)}, UR: {(x, upper_y)}, LL: {(upper_x, upper_y + side_length)}, LR: {(x, upper_y + side_length)}")
                    print(array[x])
                    try:
                        # check bottom left
                        print("Check LL")
                        if is_hash(array[upper_x][upper_y + side_length]):
                            print("LL was a hash!")
                            print("Check LR")
                            # check bottom right
                            if is_hash(array[x][upper_y + side_length]):
                                print("LR was a hash!")
                                total_squares += 1
                        else:
                            print("not a hash")
                    except:
                        # ignore OOB
                        continue

                xs.clear()
    
    print("TOTAL:")
    print(total_squares)
    return total_squares

def is_hash(input: str) -> bool:
    return input == "#"

if __name__ == "__main__":
    solve()