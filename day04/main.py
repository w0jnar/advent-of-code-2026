def build_barcode_list(file_name: str) -> list[str]:
    barcode_list = []
    with open(file_name) as f:
        for line in f:
            barcode_list.append(line[:-1])
    return barcode_list


def calc_barcode_total(barcode_list: list[str]) -> int:
    total = 0
    for barcode in barcode_list:
        barcode_length = len(barcode)
        for period in range(1, barcode_length + 1):
            is_match = True
            for offset in range(period):
                barcode_slice_set = set(barcode[offset::period])
                barcode_slice_set.discard("?")
                if len(barcode_slice_set) > 1:
                    is_match = False
                    break
            if is_match:
                total += period
                break
    return total


# part one
def part1(file_name: str) -> int:
    barcode_list = build_barcode_list(file_name)
    return calc_barcode_total(barcode_list)


# part two
def part2(file_name: str) -> int:
    barcode_list = build_barcode_list(file_name)
    barcode_list = ["".join(barcode_list)]
    return calc_barcode_total(barcode_list)


if __name__ == "__main__":
    answer = part1("day04\\input_example.txt")
    print(f"P1: {answer}")

    answer = part1("day04\\input.txt")
    print(f"P1: {answer}")

    answer = part2("day04\\input_example_part2.txt")
    print(f"P2: {answer}")

    answer = part2("day04\\input.txt")
    print(f"P2: {answer}")
