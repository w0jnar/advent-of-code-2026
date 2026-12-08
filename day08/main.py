def get_input(file_name: str) -> tuple[str, int, int]:
    input_list = []
    with open(file_name) as f:
        for line in f:
            input_list.append(line[:-1].split(": ")[1])
    return (input_list[0], int(input_list[1]), int(input_list[2]))


# part one & two
def solve(file_name: str, is_part2: bool = False) -> str:
    seed, start, length = get_input(file_name)
    if is_part2:
        start += 100_000_000_000_000
    pass_list = list(seed)
    total_length = start + length
    current_length = len(pass_list)
    step_list: list[tuple[int, int]] = []
    position = 0
    while current_length < total_length:
        slice_end = min(current_length, position * 2 + 1)
        added_length = slice_end - position
        step_list.append((position, current_length))
        current_length += added_length
        position += 1
    output_list: list[str] = []
    for i in range(start - 1, total_length - 1):
        reverse_list_position = i
        for step_position, step_length in reversed(step_list):
            if reverse_list_position >= step_length:
                offset = reverse_list_position - step_length
                slice_end = min(step_length, step_position * 2 + 1)
                reverse_list_position = slice_end - offset - 1
        output_list.append(pass_list[reverse_list_position])
    return "".join(output_list)


if __name__ == "__main__":
    answer = solve("day08\\input_example.txt")
    print(f"P1: {answer}")

    answer = solve("day08\\input.txt")
    print(f"P1: {answer}")

    answer = solve("day08\\input_example.txt", True)
    print(f"P2: {answer}")

    answer = solve("day08\\input.txt", True)
    print(f"P2: {answer}")
