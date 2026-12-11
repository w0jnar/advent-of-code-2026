def build_instruction_list(file_name: str) -> list[str]:
    instruction_list = []
    with open(file_name) as f:
        for line in f:
            instruction_list.append(line[:-1].split())
    return instruction_list


# part one
def part1(file_name: str) -> int:
    instruction_list = build_instruction_list(file_name)
    acc = 2026
    for instruction in instruction_list:
        sign = instruction[3]
        num = int(instruction[2]) if sign == "-" else int(instruction[4])
        if len(instruction) > 5:
            comp_sign = instruction[-2]
            comp_num = instruction[-1]
            if not eval(f"{acc} {comp_sign} {comp_num}"):
                continue
        if sign == "+":
            acc += num
        else:
            acc = num - acc
    return acc


# part two
def part2(file_name: str) -> int:
    instruction_list = build_instruction_list(file_name)
    interval_list = [(2026, 2026)]
    for instruction in reversed(instruction_list):
        sign = instruction[3]
        num = int(instruction[2]) if sign == "-" else int(instruction[4])
        if len(instruction) > 5:
            comp_sign = instruction[-2]
            comp_num = int(instruction[-1])
        else:
            comp_sign = None
            comp_num = None
        next_interval_list: list[tuple[int, int]] = []
        for left, right in interval_list:
            if sign == "+":
                previous_left = left - num
                previous_right = right - num
            else:
                previous_left = num - right
                previous_right = num - left
            left_cond = previous_left
            right_cond = previous_right
            if comp_sign:
                if comp_sign == ">":
                    left_cond = max(left_cond, comp_num + 1)  # type: ignore - it doesn't like comp_num being set to None, but it feel wrong setting it to something else/leaving it
                else:
                    right_cond = min(right_cond, comp_num - 1)  # type: ignore
            if left_cond <= right_cond:
                next_interval_list.append((left_cond, right_cond))
            if comp_sign:
                if comp_sign == ">":
                    branch_left, branch_right = left, min(right, comp_num)  # type: ignore
                else:
                    branch_left, branch_right = max(left, comp_num), right  # type: ignore
                if branch_left <= branch_right:
                    next_interval_list.append((branch_left, branch_right))
        next_interval_list.sort()
        merged_list: list[list[int]] = []
        for left, right in next_interval_list:
            if not merged_list:
                merged_list.append([left, right])
            else:
                previous_right = merged_list[-1][1]
                if left <= previous_right + 1:
                    merged_list[-1][1] = max(previous_right, right)
                else:
                    merged_list.append([left, right])
        interval_list = [(item[0], item[1]) for item in merged_list]
    return sum(right - left + 1 for left, right in interval_list)


if __name__ == "__main__":
    answer = part1("day11\\input_example.txt")
    print(f"P1: {answer}")

    answer = part1("day11\\input.txt")
    print(f"P1: {answer}")

    answer = part2("day11\\input_example.txt")
    print(f"P2: {answer}")

    answer = part2("day11\\input.txt")
    print(f"P2: {answer}")
