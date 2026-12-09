# with open("./inputday7.txt", "r", encoding='utf-8-sig') as file:
#     file = file.read().splitlines()
#     points_dict = {}
#     known_coordinates = {}
#     for line in file:
#         line = line.split(" is ")
#         point = line[0]
#         instruction = line[1]
#         if line[0] not in points_dict:
#             points_dict[line[0]] = []
#         points_dict[point].append(instruction)
#         if instruction.startswith("at "):
#             instruction = instruction.split(',')
#             instruction[0] = instruction[0].replace("at ", "")
#             known_coordinates[point] = (int(instruction[0]), int(instruction[1]))
# while "X" not in known_coordinates:
#     previous_count = len(known_coordinates)
#     for point, instructions in points_dict.items():
#         for instruction in instructions:
#             if "from" in instruction:
#                 instruction = instruction.split(" from ")
#                 offset_x, offset_y = instruction[0].split(',')
#                 if instruction[
#                     1
#                 ] in known_coordinates and point not in known_coordinates:
#                     x, y = known_coordinates[instruction[1]]
#                     known_coordinates[point] = (x + int(offset_x), y + int(offset_y))
#                 elif instruction[
#                     1
#                 ] not in known_coordinates and point in known_coordinates:
#                     x, y = known_coordinates[point]
#                     known_coordinates[instruction[1]] = (
#                         x - int(offset_x),
#                         y - int(offset_y),
#                     )
# 
#             elif instruction.startswith("between "):
#                 instruction = instruction.split(" and ")
#                 instruction[0] = instruction[0].replace("between ", "")
#                 left = instruction[0]
#                 right = instruction[1]
#                 if (
#                         left in known_coordinates and right in known_coordinates and
#                         point not
#                         in known_coordinates):
#                     x1, y1 = known_coordinates[left]
#                     x2, y2 = known_coordinates[right]
#                     known_coordinates[point] = ((x1 + x2) / 2, (y1 + y2) / 2)
#                 elif (point in known_coordinates and left not in known_coordinates and
#                       right in known_coordinates):
#                     x1, y1 = known_coordinates[point]
#                     x2, y2 = known_coordinates[right]
#                     known_coordinates[left] = (((2 * x1) - x2), ((2 * y1) - y2))
#                 elif (point in known_coordinates and right not in known_coordinates and
#                       left in known_coordinates):
#                     x1, y1 = known_coordinates[point]
#                     x2, y2 = known_coordinates[left]
#                     known_coordinates[right] = ((2 * x1) - x2, (2 * y1) - y2)
#     if len(known_coordinates) == previous_count:
#         print("No more coordinates can be discovered.")
#         break
# 
#     print(f"Known coordinates: {len(known_coordinates)}")
# print(known_coordinates.get("X"))
# for point in ["X", "PHP", "FQKVDM", "TQMJ", "NNTJGB", "CD"]:
#     print(point, known_coordinates.get(point))

# all of the above was a useless algorythmn but I keep it in here

from sympy import Symbol, linsolve

equations = []

with open("./inputday7.txt", "r", encoding="utf-8-sig") as file:
    for line in file.read().splitlines():
        if not line.strip():
            continue

        name, instruction = line.split(" is ")
        point = Symbol(name)

        # Absolute coordinates
        if instruction.startswith("at "):
            x, y = map(int, instruction.replace("at ", "").split(","))
            equations.append((point, x, y))

        # Relative coordinates
        elif " from " in instruction:
            offset, reference = instruction.split(" from ")
            dx, dy = map(int, offset.split(","))

            reference = Symbol(reference)

            equations.append((point - reference, dx, dy))

        # Midpoint coordinates
        elif instruction.startswith("between "):
            left, right = instruction.replace("between ", "").split(" and ")

            left = Symbol(left)
            right = Symbol(right)

            equations.append((2 * point - left - right, 0, 0))


# Collect all location names
variables = set()

for expression, x, y in equations:
    variables.update(expression.free_symbols)

variables = sorted(variables, key=str)

# Build separate equation systems for X and Y coordinates
equations_x = []
equations_y = []

for expression, x, y in equations:
    equations_x.append(expression - x)
    equations_y.append(expression - y)

# Solve both equation systems
solution_x = linsolve(equations_x, variables)
solution_y = linsolve(equations_y, variables)

# Extract the coordinates of location X
if not solution_x or not solution_y:
    print("No solution found.")
else:
    index = variables.index(Symbol("X"))

    x = next(iter(solution_x))[index]
    y = next(iter(solution_y))[index]

    if x.free_symbols or y.free_symbols:
        print("Not enough information to determine X.")
    else:
        print(f"X is at {x},{y}")