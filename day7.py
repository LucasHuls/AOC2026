import numpy as np

EXAMPLE = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""


def parse(text):
    rules = []
    for line in text.splitlines():
        name, rule = line.split(" is ")
        rules.append((name, rule))
    return rules


def find(rules, name):
    rule = rules[name]

    if rule.startswith("at "):
        x, y = rule[3:].split(",")
        return int(x), int(y)

    if rule.startswith("between "):
        first, second = rule[8:].split(" and ")
        x1, y1 = find(rules, first)
        x2, y2 = find(rules, second)
        return (x1 + x2) // 2, (y1 + y2) // 2

    move, other = rule.split(" from ")
    dx, dy = move.split(",")
    x, y = find(rules, other)
    return x + int(dx), y + int(dy)


def part1(rules):
    x, y = find(dict(rules), "SHOVEL")
    return f"{x},{y}"


def part2(rules):
    rows = []
    values = []
    for name, rule in rules:
        row = {}
        value = [0, 0]
        if rule.startswith("at "):
            row[name] = 1
            value = [int(n) for n in rule[3:].split(",")]
        elif rule.startswith("between "):
            first, second = rule[8:].split(" and ")
            row[name] = 2
            row[first] = row.get(first, 0) - 1
            row[second] = row.get(second, 0) - 1
        else:
            move, other = rule.split(" from ")
            row[name] = 1
            row[other] = row.get(other, 0) - 1
            value = [int(n) for n in move.split(",")]
        rows.append(row)
        values.append(value)

    names = sorted({name for row in rows for name in row})
    matrix = np.zeros((len(rows), len(names)))
    for i, row in enumerate(rows):
        for name, number in row.items():
            matrix[i][names.index(name)] = number

    solution = np.linalg.lstsq(matrix, np.array(values), rcond=None)[0]
    x, y = solution[names.index("X")]
    return f"{round(x)},{round(y)}"


with open("day7-input.txt") as x:
    data = parse(x.read())

# print("exammple 1:", part1(parse(EXAMPLE)))
print("part 1:", part1(data))
print("part 2:", part2(data))
