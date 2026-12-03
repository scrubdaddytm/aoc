from aoc.cli import file_input


def get_map(file):
    single_map = []
    while line := file.readline().strip():
        single_map.append(line)
    return single_map


def main() -> None:
    maps = []
    with file_input() as file:
        while single_map := get_map(file):
            maps.append(single_map)
    print(f"maps: {len(maps)}")

    for single_map in maps:
        p1 = 0
        p2 = 0

        size = len(single_map)
        for i in range(size):
            for j in range(size):
                for d in range(1, min(size - i, size - j)):
                    if (
                        single_map[i][j] == "#"
                        and single_map[i][j+d] == "#"
                        and single_map[i+d][j+d] == "#"
                        and single_map[i+d][j] == "#"
                    ):
                        p1 += 1

                    if d > 1:
                        for r in range(1, d):
                            if (
                                single_map[i][j+r] == "#"
                                and single_map[i+r][j+d] == "#"
                                and single_map[i+d][j+d-r] == "#"
                                and single_map[i+d-r][j] == "#"
                            ):
                                p2 += 1


        print(f"Part 1: {p1}")
        print(f"Part 2: {p1+p2}\n")


if __name__ == "__main__":
    main()
