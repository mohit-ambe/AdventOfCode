file = open("input.txt", "r")
myin = [line.strip() for line in file.readlines()]
file.close()

trees = set()
GRID_SIZE = len(myin)

for i, line in enumerate(myin):
    for j, char in enumerate(line):
        if char == "#":
            trees.add((i, j))

trees = sorted(trees)


def part_one():
    total = 0
    for tl in trees:
        tly, tlx = tl
        for side_length in range(1, GRID_SIZE):
            tr = (tly, tlx + side_length)
            bl = (tly + side_length, tlx)
            br = (tly + side_length, tlx + side_length)
            if tr in trees and bl in trees and br in trees:
                total += 1
    print(total)


def part_two():
    total = 0
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            t1y, t1x = trees[i]
            t2y, t2x = trees[j]
            if t2x > t1x:
                continue
            dy, dx = t2y - t1y, t2x - t1x
            if (t1y - dx, t1x + dy) in trees and (t2y - dx, t2x + dy) in trees:
                total += 1
    print(total)


part_one()
part_two()