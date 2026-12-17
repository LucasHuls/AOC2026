from math import isqrt


EXAMPLE = """Seed: abcde
Password start: 60
Password length: 8
"""


def parse(text):
    seed, start, length = (line.split(": ")[1] for line in text.splitlines())
    return seed, int(start), int(length)


def part1(data):
    word, start, length = data
    start -= 1
    end = start + length
    step = 1

    while len(word) < end:
        offset = step - 1
        word += word[offset:offset + step][::-1]
        step += 1

    return word[start:end]


def letter_at(seed, position):
    while position > len(seed):
        offset = position - len(seed) - 1
        step = (1 + isqrt(1 + 8 * offset)) // 2
        end = len(seed) + step * (step + 1) // 2
        position = step + (end - position)

    return seed[position - 1]


def part2(data):
    seed, start, length = data
    start += 100_000_000_000_000
    return "".join(letter_at(seed, i) for i in range(start, start + length))


if __name__ == "__main__":
    with open("day8-input.txt") as x:
        data = parse(x.read())

    assert part1(parse(EXAMPLE)) == "dceacbed"
    assert part2(parse(EXAMPLE)) == "edebcaac"
    print("part 1:", part1(data))
    print("part 2:", part2(data))
