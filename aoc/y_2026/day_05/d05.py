from aoc.cli import file_input
from itertools import product
from functools import cache
from collections import defaultdict, deque


@cache
def replace(val, replacement):
    result = []
    for c in str(val):
        result.append(str(replacement.get(int(c), int(c))))
    return int("".join(result))


@cache
def press(val, button):
    result = val
    if button[0] == None:
        result = (val * 10) + button[1]
    elif button[0] == "*":
        result = val * button[1]
    elif button[0] == "/":
        result = val // button[1]
    elif button[0] == "->":
        result = replace(val, button[1])
    elif button[0] == "oct":
        result = int(oct(val)[2:])
    else:
        result = val // 10

    if result >= 10_000:
        return val
    return result


def main() -> None:
    raw_buttons = ""
    with file_input() as file:
        while line := file.readline():
            raw_buttons = line.split()

    buttons = []
    for button in raw_buttons:
        button = button[1:-1]
        if button[0] in {"*", "/"}:
            buttons.append((button[0], int(button[1])))
        elif button in {"oct", "bksp"}:
            buttons.append((button, None))
        elif len(button) == 1:
            buttons.append((None, int(button)))
        else:
            buttons.append(("->", frozendict({int(button[0]):int(button[3])})))

    reachable = set()

    for presses in product(buttons, repeat=3):
        val = 0
        for button in presses:
            new_val = press(val, button)
            val = new_val
            reachable.add(val)

    p1 = sum(reachable)

    pressed = defaultdict(set)
    q = deque([0])
    while q:
        val = q.pop()
        for button in buttons:
            if button in pressed[val]:
                continue
            pressed[val].add(button)

            new_val = press(val, button)
            if val == new_val:
                continue
            q.append(new_val)

    p2 = sum(pressed.keys())

    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
