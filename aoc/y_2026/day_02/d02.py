from aoc.cli import file_input
from itertools import cycle
from collections import Counter


def roygbv():
    return cycle("roygbv")


def vbgyor():
    return cycle("vbgyor")


def main() -> None:
    lines = []
    with file_input() as file:
        while line := file.readline().strip():
            lines.append(line)

    for line in lines:
        print(line)
        signals = roygbv()
        next_signal = next(signals)
        p1 = 1
        for c in line:
            next_signal = next(signals)
            while next_signal != c:
                next_signal = next(signals)
                p1 += 1

        counter = Counter(line)
        signals = roygbv()
        next_signal = next(signals)
        p2 = 0
        order = ""
        for _ in range(len(line)):
            backwards = vbgyor()
            while next(backwards) != next_signal:
                continue

            choice = next_signal
            while counter[choice] == 0:
                choice = next(backwards)
            counter[choice] -= 1

            order += choice

            if next_signal == choice:
                next_signal = next(signals)
                p2 += 1
            while next_signal != choice:
                next_signal = next(signals)
                p2 += 1
        print(order)

        print(f"Part 1: {p1}")
        print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
