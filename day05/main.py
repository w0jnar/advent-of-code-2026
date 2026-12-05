import re
import sys
from itertools import chain, product


def build_button_list(file_name: str) -> list[str]:
    with open(file_name) as f:
        return f.read().replace("[", "").replace("]", "").split()


# part one
def part1(file_name: str) -> int:
    button_list = build_button_list(file_name)
    num_set: set[int] = set()
    button_permutation_generator = chain.from_iterable(
        product(button_list, repeat=r) for r in range(4)
    )
    for perm in button_permutation_generator:
        current_value = "0"
        for button in perm:
            if re.fullmatch(r"\d", button):
                current_value += button
            elif re.fullmatch(r"\*\d", button):
                current = int(current_value)
                new = current * int(button[1])
                current_value = str(new)
            elif re.fullmatch(r"\/\d", button):
                current = int(current_value)
                new = current // int(button[1])
                current_value = str(new)
            elif re.fullmatch(r"\d\-\>\d", button):
                current_value = current_value.replace(button[0], button[-1])
            elif button == "oct":
                current_value = str(oct(int(current_value)))[2:]
            elif button == "bksp":
                if len(current_value) == 1:
                    current_value = "0"
                else:
                    current_value = current_value[:-1]
        num_set.add(int(current_value))
    return sum(num_set)


# part two
def button_presses(button_list: list[str], num_set: set[str], value: str) -> str | None:
    if value in num_set:
        return
    num_set.add(value)
    for button in button_list:
        if re.fullmatch(r"\d", button):
            new_value = value + button
        elif re.fullmatch(r"\*\d", button):
            current = int(value)
            new = current * int(button[1])
            new_value = str(new)
        elif re.fullmatch(r"\/\d", button):
            current = int(value)
            new = current // int(button[1])
            new_value = str(new)
        elif re.fullmatch(r"\d\-\>\d", button):
            new_value = value.replace(button[0], button[-1])
        elif button == "oct":
            new_value = str(oct(int(value)))[2:]
        else:  # elif button == "bksp": # for less lint noiseS
            if len(value) == 1:
                new_value = "0"
            else:
                new_value = value[:-1]
        new_value = str(int(new_value))
        if len(new_value) > 4:
            continue
        if new_value in num_set:
            continue
        button_presses(button_list, num_set, new_value)
    return value


def part2(file_name: str) -> int:
    button_list = build_button_list(file_name)
    num_set: set[str] = set()
    sys.setrecursionlimit(10000)
    button_presses(button_list, num_set, "0")
    return sum(int(i) for i in num_set)


if __name__ == "__main__":
    answer = part1("day05\\input_example.txt")
    print(f"P1: {answer}")

    answer = part1("day05\\input.txt")
    print(f"P1: {answer}")

    answer = part2("day05\\input_example.txt")
    print(f"P2: {answer}")

    answer = part2("day05\\input.txt")
    print(f"P2: {answer}")
