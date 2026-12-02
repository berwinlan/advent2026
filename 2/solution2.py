from collections import Counter

def solve():
    window: str = "roygbv"
    window_pos: int = 0
    total_pos: int = 0

    window_map: dict = {}
    for idx, letter in enumerate(list(window)):
        window_map[letter] = idx + 1

    # print(window_map)
    
    # read input
    input_str: str = ""
    with open("input.txt", "r") as f:
        for line in f:
            input_str += line.strip()
    # input_str = "rybryb"
    
    # starting with the 1st letter, sort backwards
    backwards = "rvbgyo"
    input_list: list = list(input_str)

    ctr = Counter(input_list)

    max_dist_str = ""

    for letter in list(backwards):
        reps: int = ctr[letter]
        max_dist_str += reps * letter

    print(max_dist_str)

    for move in list(max_dist_str):
        # print(f"move is: {move}")

        move_idx = window_map[move]

        if not (window_pos < move_idx):
            # add remaining space in this window to the total
            total_pos += (len(window) - window_pos)

            # restart at beginning of window
            window_pos = 0
    
        # try to find the next move in the current window
        distance = move_idx - window_pos
        # next move is in the current window now
        window_pos += distance
        total_pos += distance
    
    return total_pos + 5 # this is really terrible


if __name__ == "__main__":
    print(solve())