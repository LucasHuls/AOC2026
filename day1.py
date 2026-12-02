from collections import Counter

EXAMPLE = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def parse(text):
    return text.split()


def multiply(counts):
    answer = 1
    for id, _ in counts:
        answer *= int(id)
    return answer


def part1(ids):
    top = Counter(ids).most_common(3)
    return multiply(top)


def part2(ids):
    bottom = Counter(ids).most_common()[-3:]
    return multiply(bottom)


with open("day1-input.txt") as x:
    data = parse(x.read())

# print("example 1:", part1(parse(EXAMPLE)))
# print("example 2:", part2(parse(EXAMPLE)))
print("part 1:", part1(data))
print("part 2:", part2(data))
