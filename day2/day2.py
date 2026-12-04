total = 0
correct_steps = ["r", "o", "y", "g", "b", "v"]
current_pos = 0
with open("./inputday2.txt", 'r', encoding="utf-8-sig") as f:
    lines = f.read()
    print(lines)
    for letters in lines.strip():
        while True:
            current_pos += 1
            total += 1
            if current_pos == 6:
                current_pos = 0
            if correct_steps[current_pos] == letters:
                break
print(total)