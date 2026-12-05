def solve():
    # read input
    array = []
    with open("input.txt", "r") as f:
        for line in f:
            array.append(list(line.strip()))

    print(array)

    total_squares = 0

    num_rows = len(array) - 1
    num_cols = len(array[0]) - 1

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
                for i in range(upper_left[0], num_cols):
                    print("row i: ")
                    print(i)
                    print(upper_left[1])
                    # get all hashes to the right of upper left
                    # in the current row
                    if (is_hash(array[i][upper_left[1]])):
                        xs.append(i)
                
                for i in range(upper_left[1], num_rows):
                    print("col i: ")
                    print(i)
                    # get all hashes below upper left
                    # in the current column
                    if (is_hash(array[upper_left[0]][i])):
                        ys.append(i)

                print("xs:")
                print(xs)
                print("ys:")
                print(ys)

                for x in xs:
                    for y in ys:
                        print("lower right:")
                        print(x, y)
                        if is_hash(array[x][y]):
                            total_squares += 1
                        print("TOTAL midpoint:")
                        print(total_squares)
        
                xs.clear()
                ys.clear()
    
    print("TOTAL:")
    print(total_squares)
    return total_squares

def is_hash(input: str) -> bool:
    return input == "#"

if __name__ == "__main__":
    print(solve())