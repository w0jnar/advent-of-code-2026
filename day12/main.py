import heapq
import sys
from collections import deque
from typing import TypeAlias

DistanceMap: TypeAlias = dict[str, dict[tuple[str, str], int]]


def build_map_dict(file_name: str) -> dict[str, list[str]]:
    map_map: dict[str, list[str]] = {}
    index = 0
    key = ""
    dict_key = ""
    with open(file_name) as f:
        for line in f:
            current_line = line[:-1]
            if "Room" in current_line:
                index = 0
                key = current_line[6]
            elif len(current_line) == 0:
                if index == 0:
                    dict_key = f"{key}r"
                    index += 1
                else:
                    dict_key = f"{key}m"
            else:
                if dict_key in map_map:
                    map_map[dict_key].append(current_line)
                else:
                    map_map[dict_key] = [current_line]
    return map_map


def build_mundance_distance_dict(map: list[str]) -> dict[tuple[str, str], int]:
    n = len(map)
    midpoint = n // 2
    entrance_dict = {
        "N": (midpoint, 0),
        "S": (midpoint, n - 1),
        "W": (0, midpoint),
        "E": (n - 1, midpoint),
    }
    for x, y in entrance_dict.values():
        if map[y][x] != ".":
            raise ValueError("Blocked Map!")
    distance_dict: dict[tuple[str, str], int] = {}
    for start_side, start_position in entrance_dict.items():
        seen = {start_position: 0}
        q = deque([start_position])
        while q:
            x, y = q.popleft()
            d = seen[(x, y)]
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nx = x + dx
                ny = y + dy
                if (
                    0 <= ny < n
                    and 0 <= nx < n
                    and map[ny][nx] == "."
                    and (nx, ny) not in seen
                ):
                    seen[(nx, ny)] = d + 1
                    q.append((nx, ny))
        for end_side, end_pos in entrance_dict.items():
            if end_pos in seen:
                distance_dict[(start_side, end_side)] = seen[end_pos]
    return distance_dict


def step_recursion(
    r_map_dict: dict[str, list[str]],
    prev_distance_dict: DistanceMap,
) -> DistanceMap:
    next_distance_dict: DistanceMap = {}
    for room_name, map in r_map_dict.items():
        n = len(map)
        midpoint = n // 2
        outer_nodes = {
            "N": (midpoint, 0, "N"),
            "S": (midpoint, n - 1, "S"),
            "W": (0, midpoint, "W"),
            "E": (n - 1, midpoint, "E"),
        }
        room_distance_dict: dict[tuple[str, str], int] = {}
        for start_side, start_node in outer_nodes.items():
            pq = [(0, start_node)]
            best = {start_node: 0}
            while pq:
                cost, (x, y, side) = heapq.heappop(pq)
                if cost > best[(x, y, side)]:
                    continue
                sub_room = map[y][x]
                for next_side in ("N", "S", "E", "W"):
                    if (side, next_side) in prev_distance_dict[sub_room]:
                        new_cost = (
                            cost + prev_distance_dict[sub_room][(side, next_side)]
                        )
                        nxt = (x, y, next_side)
                        if new_cost < best.get(nxt, sys.maxsize):
                            best[nxt] = new_cost
                            heapq.heappush(pq, (new_cost, nxt))
                adjacent: tuple[int, int, str] | None = None
                if side == "N" and y > 0:
                    adjacent = (x, y - 1, "S")
                elif side == "S" and y < n - 1:
                    adjacent = (x, y + 1, "N")
                elif side == "W" and x > 0:
                    adjacent = (x - 1, y, "E")
                elif side == "E" and x < n - 1:
                    adjacent = (x + 1, y, "W")
                if adjacent and cost + 1 < best.get(adjacent, sys.maxsize):
                    best[adjacent] = cost + 1
                    heapq.heappush(pq, (cost + 1, adjacent))
            for end_side, end_node in outer_nodes.items():
                if end_node in best:
                    room_distance_dict[(start_side, end_side)] = best[end_node]
        next_distance_dict[room_name] = room_distance_dict
    return next_distance_dict


# part one
def part1(file_name: str) -> int:
    map_dict = build_map_dict(file_name)
    r_map_dict = {key[0]: map for key, map in map_dict.items() if key[1] == "r"}
    distance_dict = {
        key[0]: build_mundance_distance_dict(map)
        for key, map in map_dict.items()
        if key[1] == "m"
    }
    for _ in range(9):
        distance_dict = step_recursion(r_map_dict, distance_dict)
    return distance_dict["T"][("W", "E")]


if __name__ == "__main__":
    answer = part1("day12\\input_example.txt")
    print(f"P1: {answer}")

    answer = part1("day12\\input.txt")
    print(f"P1: {answer}")
