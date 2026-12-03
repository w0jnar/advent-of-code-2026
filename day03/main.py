from itertools import combinations


def build_coordinate_list(file_name: str) -> list[tuple[int, int]]:
    coordinate_list = []
    with open(file_name) as f:
        for y, line in enumerate(f):
            for x, char in enumerate(line[:-1]):
                if char == "#":
                    coordinate_list.append((x, y))
    return coordinate_list


# part one
def part1(file_name: str) -> int:
    coordinate_list = build_coordinate_list(file_name)
    squares = 0
    for (x1, y1), (x2, y2) in combinations(coordinate_list, 2):
        if abs(x2 - x1) == abs(y2 - y1):
            if (x1, y2) in coordinate_list and (x2, y1) in coordinate_list:
                squares += 1
    return squares // 2  # account for duplicate squares


# part two
def part2(file_name: str) -> int:
    coordinate_list = build_coordinate_list(file_name)
    squares = 0
    for (x1, y1), (x2, y2) in combinations(coordinate_list, 2):
        dx = x2 - x1
        dy = y2 - y1
        if (x1 - dy, y1 + dx) in coordinate_list and (
            x2 - dy,
            y2 + dx,
        ) in coordinate_list:
            squares += 1
        if (x1 + dy, y1 - dx) in coordinate_list and (
            x2 + dy,
            y2 - dx,
        ) in coordinate_list:
            squares += 1
    return squares // 4  # account for duplicate squares


if __name__ == "__main__":
    answer = part1("day03\\input_example.txt")
    print(f"P1: {answer}")

    answer = part1("day03\\input.txt")
    print(f"P1: {answer}")

    answer = part2("day03\\input_example.txt")
    print(f"P2: {answer}")

    answer = part2("day03\\input.txt")
    print(f"P2: {answer}")
