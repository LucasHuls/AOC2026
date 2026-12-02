COLORS = "roygbv"
EXAMPLE = "obbvb"


def parse(text):
    return text.strip()


def distance(current, target):
    steps = (target - current) % 6
    if steps == 0:
        steps = 6
    return steps


def part1(program):
    position = 0
    total = 0

    for color in program:
        target = COLORS.index(color)
        total += distance(position, target)
        position = target
    return total


def part2(program):
    left = list(program)
    position = 0
    total = 0

    while left:
        best = max(left, key=lambda c: distance(position, COLORS.index(c)))
        left.remove(best)
        total += distance(position, COLORS.index(best))
        position = COLORS.index(best)

    return total


with open("day2-input.txt") as x:
    data = parse(x.read())

# print("example 1:", part1(EXAMPLE))
# print("example 2:", part2(EXAMPLE))
print("part 1:", part1(data))
print("part 2:", part2(data))
