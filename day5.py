def parse(text):
    return text.replace("[", "").replace("]", "").split()


def press(value, button):
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return value // 10
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    return int(str(value) + button)


def part1(buttons):
    seen = {0}
    current = {0}

    for _ in range(3):
        next_values = set()
        for value in current:
            for button in buttons:
                next_values.add(press(value, button))
        seen.update(next_values)
        current = next_values

    return sum(seen)


def part2(buttons):
    seen = {0}
    todo = [0]

    while todo:
        value = todo.pop()
        for button in buttons:
            next_value = press(value, button)
            if next_value > 9999:
                next_value = value
            if next_value not in seen:
                seen.add(next_value)
                todo.append(next_value)

    return sum(seen)


with open("day5-input.txt") as x:
    data = parse(x.read())

print("part 1:", part1(data))
print("part 2:", part2(data))
