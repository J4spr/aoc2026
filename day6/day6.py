with open("./inputday6.txt", 'r', encoding='utf-8-sig') as file:
    file = file.read().splitlines()
    light_neighbours = {}
    for line in file:
        line = line.split('-')
        light_id = line[0]
        connected_light_ids = line[1]
        connected_light_ids = connected_light_ids.split(',')
        light_neighbours[light_id] = connected_light_ids
        for light in connected_light_ids:
            current_light = light_neighbours[light]
print(light_neighbours)
for k, v in light_neighbours.items():
    print(f"{k} has these values: {v}")
