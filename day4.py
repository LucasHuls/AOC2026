EXAMPLE = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""


def parse(text):
    return text.split()


def fits(barcode, length):
    seen = {}
    for i, color in enumerate(barcode):
        if color == "?":
            continue
        spot = i % length
        if spot in seen and seen[spot] != color:
            return False
        seen[spot] = color
    return True


def shortest(barcode):
    for length in range(1, len(barcode) + 1):
        if fits(barcode, length):
            return length


def part1(barcodes):
    total = 0
    for barcode in barcodes:
        total += shortest(barcode)
    return total


def part2(barcodes):
    return shortest("".join(barcodes))


with open("day4-input.txt") as x:
    data = parse(x.read())

# print("example 1:", part1(parse(EXAMPLE)))
# print("example 2:", part2(parse(EXAMPLE)))
print("part 1:", part1(data))
print("part 2:", part2(data))
