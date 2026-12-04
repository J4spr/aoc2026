total = 0
correct_steps = ["r", "o", "y", "g", "b", "v"]
current_pos = 0
current_color = 0
color_dict = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
remaining_instructions = 0

with open("./inputday2.txt", 'r', encoding="utf-8-sig") as f:
    lines = f.read()
    print(lines)
    for letter in lines.strip():
        color_dict[letter] += 1
print(color_dict)
for nums in color_dict.values():
    remaining_instructions += nums
while remaining_instructions > 0:
    current_color = correct_steps[current_pos]

    if color_dict[current_color] > 0:
        total += 6
        color_dict[current_color] -= 1
        remaining_instructions -= 1
    else:
        search_pos = current_pos
        distance = 6
        while True:
            search_pos -= 1
            distance -= 1
            if search_pos < 0:
                search_pos = 5
            if color_dict[correct_steps[search_pos]] > 0:
                break
        current_pos = search_pos
        total += distance
        color_dict[correct_steps[search_pos]] -= 1
        remaining_instructions -= 1

print(total)
