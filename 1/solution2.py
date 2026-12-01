from collections import Counter

def solve():
    ctr = Counter()

    with open("input.txt", "r") as f:
        for line in f:
            ctr.update([line.strip()])

    start = 1
    for tup in ctr.most_common()[-3:]:
        start *= int(tup[0])

    return start

if __name__ == "__main__":
    print(solve())
