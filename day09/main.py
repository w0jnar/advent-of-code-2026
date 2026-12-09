def build_file_map(file_name: str) -> list[list[str]]:
    file_map: list[list[str]] = []
    with open(file_name) as f:
        for line in f:
            file_map.append(list(line[:-1]))
    return file_map


def to_key(file_map: list[list[str]]) -> str:
    return "".join(["".join(i) for i in file_map])


def propagate_circuit(file_map: list[list[str]]):
    state_dict: dict[str, int] = {}
    height = len(file_map)
    width = len(file_map[0])
    while to_key(file_map) not in state_dict:
        state_dict[to_key(file_map)] = 1
        for y in range(height):
            for x in range(width):
                if file_map[y][x] == ".":
                    upper_index = y - 1
                    lower_index = y + 1
                    left_index = x - 1
                    right_index = x + 1

                    maybe_list: list[str] = []

                    # either exactly 2 good edges or exactly 2 bad edges
                    if upper_index < 0 or file_map[upper_index][x] in (
                        "#",
                        "-",
                        "L",
                        "J",
                    ):
                        upper_edge = False
                    elif file_map[upper_index][x] == ".":
                        upper_edge = True
                        maybe_list.append("upper")
                    else:
                        upper_edge = True

                    if lower_index >= height or file_map[lower_index][x] in (
                        "#",
                        "-",
                        "F",
                        "7",
                    ):
                        lower_edge = False
                    elif file_map[lower_index][x] == ".":
                        lower_edge = True
                        maybe_list.append("lower")
                    else:
                        lower_edge = True

                    if left_index < 0 or file_map[y][left_index] in (
                        "#",
                        "|",
                        "7",
                        "J",
                    ):
                        left_edge = False
                    elif file_map[y][left_index] == ".":
                        left_edge = True
                        maybe_list.append("left")
                    else:
                        left_edge = True

                    if right_index >= width or file_map[y][right_index] in (
                        "#",
                        "|",
                        "F",
                        "L",
                    ):
                        right_edge = False
                    elif file_map[y][right_index] == ".":
                        right_edge = True
                        maybe_list.append("right")
                    else:
                        right_edge = True

                    if (
                        sum((upper_edge, lower_edge, left_edge, right_edge))
                        - len(maybe_list)
                        >= 2
                    ):
                        for maybe in maybe_list:
                            if maybe == "upper":
                                upper_edge = False
                            elif maybe == "lower":
                                lower_edge = False
                            elif maybe == "left":
                                left_edge = False
                            elif maybe == "right":
                                right_edge = False

                    if upper_edge and lower_edge and not left_edge and not right_edge:
                        file_map[y][x] = "|"
                    elif upper_edge and not lower_edge and left_edge and not right_edge:
                        file_map[y][x] = "J"
                    elif upper_edge and not lower_edge and not left_edge and right_edge:
                        file_map[y][x] = "L"
                    elif not upper_edge and lower_edge and left_edge and not right_edge:
                        file_map[y][x] = "7"
                    elif not upper_edge and lower_edge and not left_edge and right_edge:
                        file_map[y][x] = "F"
                    elif not upper_edge and not lower_edge and left_edge and right_edge:
                        file_map[y][x] = "-"


def calc_microseconds(file_map: list[list[str]]) -> int:
    height = len(file_map)
    width = len(file_map[0])
    total = 0
    for y in range(height):
        for x in range(width):
            if file_map[y][x] == "|":
                microseconds = 2
            elif file_map[y][x] == "-":
                microseconds = 3
            elif file_map[y][x] == "F":
                microseconds = 5
            elif file_map[y][x] == "7":
                microseconds = 7
            elif file_map[y][x] == "L":
                microseconds = 11
            elif file_map[y][x] == "J":
                microseconds = 13
            else:
                continue
            total += microseconds * (1 + y + (x * 1000))
    return total


# part one
def part1(file_name: str) -> int:
    file_map = build_file_map(file_name)
    propagate_circuit(file_map)
    return calc_microseconds(file_map)


# part two
DIRECTIONS = {
    "|": ((-1, 0), (1, 0)),
    "-": ((0, -1), (0, 1)),
    "F": ((1, 0), (0, 1)),
    "7": ((1, 0), (0, -1)),
    "L": ((-1, 0), (0, 1)),
    "J": ((-1, 0), (0, -1)),
}


def get_candidates(file_map: list[list[str]], x: int, y: int) -> list[str]:
    height = len(file_map)
    width = len(file_map[0])
    valid_list: list[str] = []
    for pipe, edges in DIRECTIONS.items():
        is_valid = True
        for dy, dx in edges:
            ny = y + dy
            nx = x + dx
            if not (0 <= ny < height and 0 <= nx < width):
                is_valid = False
                break
            neighbor = file_map[ny][nx]
            if neighbor == "#":
                is_valid = False
                break
            if neighbor != "." and (-dy, -dx) not in DIRECTIONS[neighbor]:
                is_valid = False
                break
        if is_valid:
            valid_list.append(pipe)
    return valid_list


def is_valid_state(file_map: list[list[str]], total_pipes: int) -> bool:
    height = len(file_map)
    width = len(file_map[0])
    visited: set[tuple[int, int]] = set()
    for y in range(height):
        for x in range(width):
            current = file_map[y][x]
            if current == "#":
                continue
            if current == ".":
                if not get_candidates(file_map, x, y):
                    return False
                continue
            if (y, x) not in visited:
                stack = [(y, x)]
                comp = {(y, x)}
                closed = True
                while stack:
                    cy, cx = stack.pop()
                    for dy, dx in DIRECTIONS[file_map[cy][cx]]:
                        ny, nx = cy + dy, cx + dx
                        if not (0 <= ny < height and 0 <= nx < width):
                            return False
                        neighbor = file_map[ny][nx]
                        if neighbor == "#":
                            return False
                        if neighbor == ".":
                            closed = False
                            continue
                        if (-dy, -dx) not in DIRECTIONS[neighbor]:
                            return False
                        if (ny, nx) not in comp:
                            comp.add((ny, nx))
                            stack.append((ny, nx))
                visited.update(comp)
                if closed and len(comp) < total_pipes:
                    return False
    return True


def solve(file_map: list[list[str]], total_pipes: int) -> list[list[str]] | None:
    propagate_circuit(file_map)
    if not is_valid_state(file_map, total_pipes):
        return None
    height = len(file_map)
    width = len(file_map[0])
    best_position: tuple[int, int] | None = None
    best_candidates: list[str] = []
    for y in range(height):
        for x in range(width):
            if file_map[y][x] == ".":
                candidates = get_candidates(file_map, x, y)
                if not candidates:
                    return None
                if best_position is None or len(candidates) < len(best_candidates):
                    best_position = (x, y)
                    best_candidates = candidates
    if best_position is None:
        return file_map
    for pipe in best_candidates:
        next_map = [row[:] for row in file_map]
        next_map[best_position[1]][best_position[0]] = pipe
        result = solve(next_map, total_pipes)
        if result is not None:
            return result
    return None


def part2(file_name: str) -> int:
    file_map = build_file_map(file_name)
    total_pipes = sum(i != "#" for row in file_map for i in row)
    solved = solve(file_map, total_pipes)
    if solved is None:
        raise ValueError("No valid circuit found")
    return calc_microseconds(solved)


if __name__ == "__main__":
    answer = part1("day09\\input_example.txt")
    print(f"P1: {answer}")

    answer = part1("day09\\input.txt")
    print(f"P1: {answer}")

    answer = part2("day09\\input_example.txt")
    print(f"P2: {answer}")

    answer = part2("day09\\input.txt")
    print(f"P2: {answer}")
