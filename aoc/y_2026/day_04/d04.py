from aoc.cli import file_input


def find_shortest_instruction_count(line: str) -> int:
    for n in range(1, len(line)):
        d = {}
        success = True
        for i, c in enumerate(line):
            if c == "?":
                continue
            elif (i%n) in d and d[i%n] != c:
                success = False
                break
            else:
                d[i%n] = c

        if success:
            return n
    return len(line)




def main() -> None:
    lines = []
    with file_input() as file:
        while line := file.readline().strip():
            lines.append(line)

    p1 = 0
    p2 = 0

    for line in lines:
        c = find_shortest_instruction_count(line)
        print(f"{c} -> {line}")
        p1 += c

    p2 = find_shortest_instruction_count("".join(lines))


    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
