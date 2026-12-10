import itertools
import math
from typing import Callable


def build_file_maps(file_name: str) -> list[list[list[str]]]:
    list_of_maps: list[list[str]] = [[]]
    index = 0
    with open(file_name) as f:
        for line in f:
            if len(line[:-1]) > 0:
                list_of_maps[index].append(line[:-1])
            else:
                index += 1
                list_of_maps.append([])
    list_of_list_of_maps: list[list[list[str]]] = []
    index = 0
    for map_list in list_of_maps:
        map_count = map_list[1].count("@")
        map_width = (len(map_list[0]) - 1) // map_count + 1
        list_of_list_of_maps.append(
            [
                [row[i : i + map_width] for row in map_list]
                for i in range(0, len(map_list[0]) - 1, map_width - 1)
            ]
        )
    # for map_of_maps in list_of_list_of_maps:
    #     for map in map_of_maps:
    #         for line in map:
    #             print(line)
    #         print()
    return list_of_list_of_maps


State = tuple[tuple[int, int], ...]


def bidirectional_bfs(
    start_state: State,
    goal_state: State,
    get_forward_neighbors: Callable[[State], list[State]],
    get_backward_neighbors: Callable[[State], list[State]],
) -> int:
    if start_state == goal_state:
        return 0
    front = {start_state}
    back = {goal_state}
    visited_front = {start_state}
    visited_back = {goal_state}
    steps = 0
    forward_turn = True
    while front and back:
        if len(front) > len(back):
            front, back = back, front
            visited_front, visited_back = visited_back, visited_front
            forward_turn = not forward_turn
        steps += 1
        next_frontier = set()
        get_neighbors = (
            get_forward_neighbors if forward_turn else get_backward_neighbors
        )
        for state in front:
            for next_state in get_neighbors(state):
                if next_state in visited_back:
                    return steps
                if next_state not in visited_front:
                    visited_front.add(next_state)
                    next_frontier.add(next_state)
        front = next_frontier
    return -1


def solve_maps(maps: list[list[str]]) -> int:
    height = len(maps[0])
    width = len(maps[0][0])
    start = ((1, 1),) * len(maps)
    goal = ((width - 2, height - 2),) * len(maps)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def is_open(index: int, x: int, y: int) -> bool:
        return 0 <= y < height and 0 <= x < width and maps[index][y][x] != "#"

    def get_forward_neighbors(state: State) -> list[State]:
        neighbors = []
        for dx, dy in directions:
            next_positions = tuple(
                (x + dx, y + dy) if is_open(index, x + dx, y + dy) else (x, y)
                for index, (x, y) in enumerate(state)
            )
            neighbors.append(next_positions)
        return neighbors

    def get_backward_neighbors(state: State) -> list[State]:
        neighbors: list[State] = []
        for dx, dy in directions:
            prev_options_per_map: list[list[tuple[int, int]]] = []
            possible = True
            for index, (x, y) in enumerate(state):
                options: list[tuple[int, int]] = []
                if is_open(index, x - dx, y - dy):
                    options.append((x - dx, y - dy))
                if not is_open(index, x + dx, y + dy):
                    options.append((x, y))
                if not options:
                    possible = False
                    break
                prev_options_per_map.append(options)
            if possible:
                neighbors.extend(itertools.product(*prev_options_per_map))
        return neighbors

    return bidirectional_bfs(start, goal, get_forward_neighbors, get_backward_neighbors)


# part one
def part1(file_name: str) -> int:
    file_maps = build_file_maps(file_name)
    total = 0
    totals_to_multi_list: list[int] = []
    for map_list in file_maps:
        for map in map_list:
            total += solve_maps([map])
        totals_to_multi_list.append(total)
        total = 0
    return math.prod(totals_to_multi_list)


# part two
def part2(file_name: str) -> int:
    file_maps = build_file_maps(file_name)
    totals_to_multi_list: list[int] = []
    for map_list in file_maps:
        totals_to_multi_list.append(solve_maps(map_list))
    return math.prod(totals_to_multi_list)


if __name__ == "__main__":
    answer = part1("day10\\input_example.txt")
    print(f"P1: {answer}")

    answer = part1("day10\\input.txt")
    print(f"P1: {answer}")

    answer = part2("day10\\input_example.txt")
    print(f"P2: {answer}")

    answer = part2("day10\\input.txt")
    print(f"P2: {answer}")
