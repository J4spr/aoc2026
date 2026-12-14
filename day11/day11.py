acc = 2026

with open("./inputday11.txt", 'r', encoding='utf-8-sig') as f:
    lines = f.read().splitlines()

    for line in lines:
        instruction = line.split()
        print(instruction)
        operation = instruction[3]
        if "if" in instruction:
            comparison_operator = instruction[7]
            comparison_value = int(instruction[8])
            if comparison_operator == '<':
                if acc >= comparison_value:
                    continue

            elif comparison_operator == '>':
                if acc <= comparison_value:
                    continue

        if operation == "+":
            number = int(instruction[4])
            acc += number
        elif operation == "-":
            number = int(instruction[2])
            acc = number - acc
print(f"acc value is {acc}")