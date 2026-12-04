grid_matrix = []
total_squares = 0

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
                remaining_left = width - x - 1
                remaining_right = height - y - 1
                point_of_break = min(remaining_left, remaining_right)
                for n in range(1, point_of_break + 1):
                    if grid_matrix[y + n][x] == '#' and grid_matrix[y][x + n] == '#' and grid_matrix[y + n][
                        x + n] == '#':
                        total_squares += 1
print(total_squares)

