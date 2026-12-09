def get_coordinates(point):
    instruction = points_dict[point]
    if instruction.startswith("at "):
        instruction = instruction.split(',')
        instruction[0] = instruction[0].replace("at ", "")
        return (int(instruction[0]), int(instruction[1]))

    elif "from " in instruction:
        instruction = instruction.split(" from ")
        x, y = get_coordinates(instruction[1])
        offset_x, offset_y = instruction[0].split(',')
        return (x + int(offset_x), y + int(offset_y))

    elif instruction.startswith("between "):
        instruction = instruction.split(" and ")
        instruction[0] = instruction[0].replace("between ", "")
        x1, y1 = get_coordinates(instruction[0])
        x2, y2 = get_coordinates(instruction[1])
        x = ((x1 + x2) / 2)
        y = ((y1 + y2) / 2)
        return (x, y)


with open("./inputday7.txt", "r", encoding='utf-8-sig') as file:
    file = file.read().splitlines()
    points_dict = {}
    for line in file:
        line = line.split(" is ")
        print(line)
        points_dict[line[0]] = line[1]
        print(points_dict)
    x,y = get_coordinates("SHOVEL")
    print(f"Shovel is at {x},{y}")
