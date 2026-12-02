from itertools import cycle


def pull_program(file_name: str) -> str:
    program: str = ""
    with open(file_name) as f:
        program = str(f.readline())[:-1]
    return program


def calc_distance(program: str) -> int:
    total = 0
    color_list = cycle(["o", "y", "g", "b", "v", "r"])
    for color in program:
        index = 1
        while color != next(color_list):
            index += 1
        total += index
    return total


def part2_sort(program: str) -> str:
    sort_order_list = ["o", "y", "g", "b", "v", "r"]
    sort_order_list.reverse()
    order_map = {char: index for index, char in enumerate(sort_order_list)}
    sorted_program = sorted(program, key=lambda x: order_map[x])
    return "".join(sorted_program)


# part one
def part1(file_name: str) -> int:
    program = pull_program(file_name)
    return calc_distance(program)


# part two
def part2(file_name: str) -> int:
    program = part2_sort(pull_program(file_name))
    return calc_distance(program)


if __name__ == "__main__":
    answer = part1("day02\\input_example.txt")
    print(f"P1: {answer}")

    answer = part1("day02\\input.txt")
    print(f"P1: {answer}")

    answer = part2("day02\\input_example.txt")
    print(f"P2: {answer}")

    answer = part2("day02\\input.txt")
    print(f"P2: {answer}")
