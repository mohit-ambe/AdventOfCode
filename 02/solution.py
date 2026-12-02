file = open("input.txt", "r")
myin = [line.strip() for line in file.readlines()]
file.close()

WAYPOINTS = "roygbv"
program = myin[0]


def travel(p):
    i = 0
    for instruction in p:
        i += 1
        while WAYPOINTS[i % len(WAYPOINTS)] != instruction:
            i += 1
    return i


def part_one():
    print(travel(program))


def part_two():
    # optimal pattern is to group letters together,
    # but also sort groups based on far they are from 'r'
    # in the waypoint string.

    optimized = ""
    for instruction in "rvbgyo":
        optimized += instruction * program.count(instruction)

    print(travel(optimized))


part_one()
part_two()
