EXAMPLE = """#####
#####
#####
#####
#####
"""


def parse(text):
    return text.split()


def find_trees(grid):
    trees = set()
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == "#":
                trees.add((row, col))
    return trees


def part1(grid):
    trees = find_trees(grid)
    total = 0

    for row, col in trees:
        for size in range(1, len(grid)):
            corners = [(row, col + size), (row + size, col), (row + size, col + size)]
            if all(c in trees for c in corners):
                total += 1

    return total


def part2(grid):
    trees = find_trees(grid)
    total = 0

    for row, col in trees:
        for row2, col2 in trees:
            down = row2 - row
            right = col2 - col
            if right > 0 and down >= 0:  # anders telt vierkant 4 keer
                corners = [(row2 + right, col2 - down), (row + right, col - down)]
                if all(c in trees for c in corners):
                    total += 1

    return total


with open("day3-input.txt") as x:
    data = parse(x.read())

# print("example 1:", part1(parse(EXAMPLE)))
# print("example 2:", part2(parse(EXAMPLE)))
print("part 1:", part1(data))
print("part 2:", part2(data))
