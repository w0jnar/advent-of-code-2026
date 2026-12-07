import z3


def build_instruction_list(file_name: str) -> list[str]:
    instruction_list = []
    with open(file_name) as f:
        for line in f:
            instruction_list.append(line[:-1])
    return instruction_list


# part one - no longer needed
# def part1(file_name: str, to_find: str) -> tuple[int, ...]:
#     instruction_list = build_instruction_list(file_name)
#     coord_dict: dict[str, tuple[int, ...]] = {}
#     position = 0
#     while len(instruction_list) > 0:
#         current_instruction = instruction_list[position]
#         instruct_pieces = current_instruction.split()
#         # assignment - A is at 10606,13707
#         if "is at" in current_instruction:
#             label = instruct_pieces[0]
#             coord = tuple([int(i) for i in instruct_pieces[-1].split(",")])
#             coord_dict[label] = coord
#             del instruction_list[position]
#         # dist from - B is +17,-161 from A
#         elif "from" in current_instruction:
#             target = instruct_pieces[-1]
#             if target in coord_dict:
#                 label = instruct_pieces[0]
#                 current_pos = coord_dict[target]
#                 coord_dist = tuple([int(i) for i in instruct_pieces[2].split(",")])
#                 coord_dict[label] = (
#                     current_pos[0] + coord_dist[0],
#                     current_pos[1] + coord_dist[1],
#                 )
#                 del instruction_list[position]
#         # between - SHOVEL is between F and C
#         elif "is between" in current_instruction:
#             left_coord = instruct_pieces[3]
#             right_coord = instruct_pieces[-1]
#             if left_coord in coord_dict and right_coord in coord_dict:
#                 label = instruct_pieces[0]
#                 left = coord_dict[left_coord]
#                 right = coord_dict[right_coord]
#                 coord_dict[label] = (
#                     int((left[0] + right[0]) / 2),
#                     int((left[1] + right[1]) / 2),
#                 )
#                 del instruction_list[position]
#         if to_find in coord_dict:
#             break
#         position += 1
#         if position >= len(instruction_list):
#             position = 0

#     return coord_dict[to_find]


# part two
def part2(file_name: str, to_find: str) -> tuple[int, int]:
    instruction_list = build_instruction_list(file_name)
    solver = z3.Solver()
    coord_dict: dict[str, tuple[z3.ArithRef, z3.ArithRef]] = {}

    def get_coords(label: str):
        if label in coord_dict:
            return coord_dict[label]
        x = z3.Real(f"{label}_x")
        y = z3.Real(f"{label}_y")
        coord_dict[label] = (x, y)
        return (x, y)

    for current_instruction in instruction_list:
        instruct_pieces = current_instruction.split()
        label = instruct_pieces[0]
        label_z3_coord = get_coords(label)
        # assignment - A is at 10606,13707
        if "is at" in current_instruction:
            coord = tuple([int(i) for i in instruct_pieces[-1].split(",")])
            solver.add(label_z3_coord[0] == coord[0])
            solver.add(label_z3_coord[1] == coord[1])
        # dist from - B is +17,-161 from A
        elif "from" in current_instruction:
            target = instruct_pieces[-1]
            target_z3_coord = get_coords(target)
            coord_dist = tuple([int(i) for i in instruct_pieces[2].split(",")])
            solver.add(label_z3_coord[0] == target_z3_coord[0] + coord_dist[0])
            solver.add(label_z3_coord[1] == target_z3_coord[1] + coord_dist[1])
        # between - SHOVEL is between F and C
        elif "is between" in current_instruction:
            left_coord = instruct_pieces[3]
            right_coord = instruct_pieces[-1]
            left_z3_coord = get_coords(left_coord)
            right_z3_coord = get_coords(right_coord)
            solver.add(
                label_z3_coord[0] - left_z3_coord[0]
                == right_z3_coord[0] - label_z3_coord[0]
            )
            solver.add(
                label_z3_coord[1] - left_z3_coord[1]
                == right_z3_coord[1] - label_z3_coord[1]
            )

    assert z3.sat == solver.check()
    result_coords = coord_dict[to_find]
    model = solver.model()
    return (model[result_coords[0]].as_long(), model[result_coords[1]].as_long())  # type: ignore - suppress .as_long() being unknown


if __name__ == "__main__":
    answer = part2("day07\\input_example.txt", "SHOVEL")
    print(f"P1: {answer[0]},{answer[1]}")

    answer = part2("day07\\input.txt", "SHOVEL")
    print(f"P1: {answer[0]},{answer[1]}")

    answer = part2("day07\\input.txt", "X")
    print(f"P2: {answer[0]},{answer[1]}")
