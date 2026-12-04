grid_matrix = []
total_squares = 0
tree_coordinates = set()
with open("./inputday3.txt", 'r', encoding='utf-8-sig') as file:
    lines = file.read().splitlines()
    for line in lines:
        if not line == '':
            grid_matrix.append(line)
    height = len(grid_matrix)
    width = len(grid_matrix[0])
    print(lines)
    for y in range(height):
        for x in range(width):
            if grid_matrix[y][x] == "#":
                tree_coordinates.add((x, y))

print(tree_coordinates)

for tree_a in tree_coordinates:
    for tree_b in tree_coordinates:
        if tree_a == tree_b:
            continue
        a_x, a_y = tree_a
        b_x, b_y = tree_b
        # dx = B.x - A.x
        dx = b_x - a_x
        # dy = B.y - A.y
        dy = b_y - a_y
        other_coords = set()
        c_x = b_x - dy
        c_y = b_y + dx

        d_x = a_x - dy
        d_y = a_y + dx
        if (c_x, c_y) in tree_coordinates and (d_x, d_y) in tree_coordinates:
            total_squares += 1

total_squares /= 4
print(total_squares)