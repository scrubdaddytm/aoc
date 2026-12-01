from aoc.cli import file_input
from collections import Counter
from math import prod


def main() -> None:
    counter = Counter()
    with file_input() as file:
        while line := file.readline().strip():
            counter[int(line)] += 1

    most_common = counter.most_common()

    p1 = prod([i[0] for i in most_common[:3]])
    p2 = prod([i[0] for i in most_common[-3:]])

    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
