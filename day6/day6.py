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
for light_id2 in light_neighbours:
    each_light_distances = set()
    for corner2 in corner_list:
        each_light_distances.add(all_distances[corner2][light_id2])
    if len(each_light_distances) == 1:
        print(light_id2)