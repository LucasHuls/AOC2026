from collections import defaultdict

EXAMPLE = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
TARGETS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}


def parse(text):
    lights = defaultdict(set)
    for line in text.splitlines():
        light, others = line.split("-")
        for other in others.split(","):
            lights[light].add(other)
            lights[other].add(light)
    return lights


def part1(lights):
    left = set(lights)

    while len(left) > 1:
        outside = set()
        for light in left:
            if len(lights[light] & left) < 4:
                outside.add(light)
        left -= outside

    return left.pop()


def find_positions(lights):
    size = int(len(lights) ** 0.5)
    corner = [light for light in lights if len(lights[light]) == 2][0]

    row = [corner]
    while len(row) < size:
        for other in lights[row[-1]]:
            if len(lights[other]) < 4 and other not in row:
                row.append(other)
                break

    grid = [row]
    placed = set(row)
    while len(grid) < size:
        new_row = []
        for light in grid[-1]:
            new_row.append((lights[light] - placed).pop())
        placed.update(new_row)
        grid.append(new_row)

    positions = {}
    for y, row in enumerate(grid):
        for x, light in enumerate(row):
            positions[light] = (x, y)
    return positions


def turn(position, option):
    x, y = position
    options = [(x, y), (-x, y), (x, -y), (-x, -y), (y, x), (-y, x), (y, -x), (-y, -x)]
    return options[option]


def part2(lights):
    positions = find_positions(lights)

    for option in range(8):
        x, y = turn(positions["1"], option)
        dx = TARGETS["1"][0] - x
        dy = TARGETS["1"][1] - y

        correct = True
        for light, target in TARGETS.items():
            x, y = turn(positions[light], option)
            if (x + dx, y + dy) != target:
                correct = False

        if correct:
            x, y = turn(positions["2026"], option)
            return f"{x + dx},{y + dy}"


with open("day6-input.txt") as x:
    data = parse(x.read())

# print("example 1:", part1(parse(EXAMPLE)))
print("part 1:", part1(data))
print("part 2:", part2(data))
