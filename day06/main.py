import networkx as nx
import numpy as np


def build_file_map(file_name: str) -> list[str]:
    with open(file_name) as f:
        return f.read().split()


def build_graph(file_name: str) -> nx.Graph:
    file_map = build_file_map(file_name)
    connection_pair_list: list[tuple[int, int]] = []
    for line in file_map:
        left, right = line.split("-")
        for right_part in right.split(","):
            connection_pair_list.append((int(left), int(right_part)))
    graph = nx.Graph()
    graph.add_edges_from(connection_pair_list)
    return graph


# part one
def part1(file_name: str) -> str:
    graph = build_graph(file_name)
    return nx.center(graph)[0]


# part two
def part2(
    file_name: str, known_coords: dict[int, tuple[int, int]], node_to_find: int
) -> tuple[int, int]:
    graph = build_graph(file_name)

    raw_node_positions = nx.kamada_kawai_layout(graph)
    known_coords_keys = list(known_coords.keys())
    src = [np.append(raw_node_positions[n], 1) for n in known_coords_keys]
    dst = [known_coords[i] for i in known_coords_keys]

    M, _, _, _ = np.linalg.lstsq(src, dst, rcond=None)

    grid_positions = {}
    for node, xy in raw_node_positions.items():
        if node in known_coords:
            grid_positions[node] = known_coords[node]
        else:
            mapped = np.append(xy, 1) @ M
            grid_positions[node] = (int(round(mapped[0])), int(round(mapped[1])))

    return grid_positions[node_to_find]


if __name__ == "__main__":
    answer = part1("day06\\input_example.txt")
    print(f"P1: {answer}")

    answer = part1("day06\\input.txt")
    print(f"P1: {answer}")

    answer = part2(
        "day06\\input_example.txt", {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7
    )
    print(f"P2: {answer[0]},{answer[1]}")

    answer = part2("day06\\input.txt", {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026)
    print(f"P2: {answer[0]},{answer[1]}")
