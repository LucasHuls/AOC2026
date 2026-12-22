EXAMPLE = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

SHAPES = {
    "|": [(-1, 0), (1, 0)],
    "-": [(0, -1), (0, 1)],
    "F": [(1, 0), (0, 1)],
    "7": [(1, 0), (0, -1)],
    "L": [(-1, 0), (0, 1)],
    "J": [(-1, 0), (0, -1)],
}
TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def parse(text):
    return [list(line) for line in text.split()]


def get(grid, row, col):
    if 0 <= row < len(grid) and 0 <= col < len(grid[0]):
        return grid[row][col]
    return "#"


def options(grid, row, col):
    result = []
    for shape, moves in SHAPES.items():
        fits = True
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            tile = get(grid, row + dr, col + dc)
            if tile == ".":
                continue
            other_connects = tile in SHAPES and (-dr, -dc) in SHAPES[tile]
            if ((dr, dc) in moves) != other_connects:
                fits = False
        if fits:
            result.append(shape)
    return result


def repair(grid):
    grid = [line[:] for line in grid]
    changed = True

    while changed:
        changed = False
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == ".":
                    shapes = options(grid, row, col)
                    if len(shapes) == 1:
                        grid[row][col] = shapes[0]
                        changed = True

    return grid


def print_time(grid):
    total = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            tile = grid[row][col]
            if tile in TIMES:
                total += TIMES[tile] * (1 + row + 1000 * col)
    return total


def part1(grid):
    return print_time(repair(grid))


def find(groups, cell):
    while groups[cell] != cell:
        cell = groups[cell]
    return cell


def connect(grid, groups, row, col):
    for dr, dc in SHAPES[grid[row][col]]:
        if get(grid, row + dr, col + dc) in SHAPES:
            groups[find(groups, (row, col))] = find(groups, (row + dr, col + dc))


def place(grid, groups, unknown, row, col, shape):
    grid[row][col] = shape
    unknown.remove((row, col))
    groups[(row, col)] = (row, col)
    connect(grid, groups, row, col)


def damaged_neighbours(grid, row, col):
    result = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        if get(grid, row + dr, col + dc) == ".":
            result.append((row + dr, col + dc))
    return result


def safe_options(grid, groups, unknown, row, col):
    result = []
    for shape in options(grid, row, col):
        ends = []
        for dr, dc in SHAPES[shape]:
            if get(grid, row + dr, col + dc) in SHAPES:
                ends.append(find(groups, (row + dr, col + dc)))
        if len(ends) == 2 and ends[0] == ends[1] and len(unknown) > 1:
            continue  # anders sluit een te kleine lus
        result.append(shape)
    return result


def solve(grid, groups, unknown, todo):
    while todo:
        row, col = todo.pop()
        if grid[row][col] != ".":
            continue
        shapes = safe_options(grid, groups, unknown, row, col)
        if not shapes:
            return None
        if len(shapes) == 1:
            place(grid, groups, unknown, row, col, shapes[0])
            todo += damaged_neighbours(grid, row, col)

    if not unknown:
        return grid

    row, col = min(unknown)
    for shape in safe_options(grid, groups, unknown, row, col):
        new_grid = [line[:] for line in grid]
        new_groups = dict(groups)
        new_unknown = set(unknown)
        place(new_grid, new_groups, new_unknown, row, col, shape)
        todo = damaged_neighbours(new_grid, row, col)
        result = solve(new_grid, new_groups, new_unknown, todo)
        if result:
            return result

    return None


def part2(grid):
    grid = repair(grid)
    groups = {}
    unknown = set()

    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] in SHAPES:
                groups[(row, col)] = (row, col)
            if grid[row][col] == ".":
                unknown.add((row, col))
    for row, col in list(groups):
        connect(grid, groups, row, col)

    return print_time(solve(grid, groups, unknown, list(unknown)))


with open("day9-input.txt") as x:
    data = parse(x.read())

# print("example 1:", part1(parse(EXAMPLE)))
# print("example 2:", part2(parse(EXAMPLE)))
print("part 1:", part1(data))
print("part 2:", part2(data))
