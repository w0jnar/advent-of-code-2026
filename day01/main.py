import heapq
import math


def build_dict(file_name: str) -> dict[int, int]:
    output_dict = {}
    with open(file_name) as f:
        for line in f:
            key = int(line[:-1])
            if key not in output_dict:
                output_dict[key] = 1
            else:
                output_dict[key] += 1
    return output_dict


# part one
def part1(file_name: str) -> int:
    output_dict = build_dict(file_name)
    top_3 = heapq.nlargest(3, output_dict.items(), key=lambda item: item[1])
    return math.prod(dict(top_3).keys())


# part two
def part2(file_name: str) -> int:
    output_dict = build_dict(file_name)
    top_3 = heapq.nsmallest(3, output_dict.items(), key=lambda item: item[1])
    return math.prod(dict(top_3).keys())


if __name__ == "__main__":
    answer = part1("day01\\input_example.txt")
    print(f"P1: {answer}")

    answer = part1("day01\\input.txt")
    print(f"P1: {answer}")

    answer = part2("day01\\input_example.txt")
    print(f"P2: {answer}")

    answer = part2("day01\\input.txt")
    print(f"P2: {answer}")
