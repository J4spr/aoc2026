# possible colors: red, orange, yellow, green , blue, violet
# possible_colors = ['r', 'o', 'y', 'g', 'b', 'v']
with open("./inputday4.txt", "r", encoding="utf-8-sig") as file:
    file = file.read().splitlines()
    total = 0
    
    file = "".join(file)
    print(file)
    for combo in range(1, (len(file) + 1)):
        pattern_dict = {}
        valid_pattern = True
        for index, character in enumerate(file):
            pattern_index = index % combo
            if not character == '?':
                if pattern_index not in pattern_dict:
                    pattern_dict[pattern_index] = character
                elif pattern_dict[pattern_index] != character:
                    valid_pattern = False
                    break
        if valid_pattern == True:
            total += combo
            break
print(total)