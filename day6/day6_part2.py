from itertools import permutations, product

with open("./inputday6.txt", 'r', encoding='utf-8-sig') as file:
    file = file.read().splitlines()
    corner_list = []
    light_neighbours = {}
    for line in file:
        line = line.split('-')
        light_id = line[0]
        connected_light_ids = line[1]
        connected_light_ids = connected_light_ids.split(',')
        for light in connected_light_ids:
            if light_id not in light_neighbours:
                light_neighbours[light_id] = set()
            if light not in light_neighbours:
                light_neighbours[light] = set()
            light_neighbours[light_id].add(light)
            light_neighbours[light].add(light_id)
# print(light_neighbours)
for k, v in light_neighbours.items():
    if len(v) == 2:
        corner_list.append(k)

# print(corner_list)
all_distances = {}
for corner in corner_list:
    current_layer = {corner}
    visited = {corner}
    distance_dict = {}
    distance = 0
    while len(current_layer) != 0:
        next_layer = set()
        for current_layer_light in current_layer:
            current_layer_light_neighbours = light_neighbours[current_layer_light]
            next_layer.update(current_layer_light_neighbours)
            distance_dict[current_layer_light] = distance
        next_layer = next_layer - visited
        visited.update(next_layer)
        current_layer = next_layer
        distance += 1
    all_distances[corner] = distance_dict
origin = corner_list[0]
x_corner, y_corner = sorted(
    (corner for corner in corner_list if corner != origin),
    key=lambda corner: all_distances[origin][corner],
)[:2]
side = all_distances[origin][x_corner]


def grid_position(light):
    from_origin = all_distances[origin][light]
    x = (from_origin - all_distances[x_corner][light] + side) // 2
    y = (from_origin - all_distances[y_corner][light] + side) // 2
    return x, y


anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
positions = {light: grid_position(light) for light in (*anchors, "2026")}

for x_axis, y_axis in permutations((0, 1)):
    for x_sign, y_sign in product((-1, 1), repeat=2):
        offset_x = anchors["1"][0] - x_sign * positions["1"][x_axis]
        offset_y = anchors["1"][1] - y_sign * positions["1"][y_axis]

        oriented = {
            light: (
                x_sign * position[x_axis] + offset_x,
                y_sign * position[y_axis] + offset_y,
            )
            for light, position in positions.items()
        }

        if all(oriented[light] == target for light, target in anchors.items()):
            x, y = oriented["2026"]
            print(f"{x},{y}")