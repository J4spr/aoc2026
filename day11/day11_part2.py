def merge_ranges(ranges):
    ranges.sort()
    merged = []

    for start, end in ranges:
        if merged and start <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))

    return merged


possible_ranges = [(2026, 2026)]

with open("./inputday11.txt", "r", encoding="utf-8-sig") as f:
    lines = f.read().splitlines()

for index, line in enumerate(reversed(lines)):
    instruction = line.split()
    operation = instruction[3]
    next_ranges = []

    if operation == "+":
        number = int(instruction[4])
    else:
        number = int(instruction[2])

    for start, end in possible_ranges:

        # Reverse the arithmetic operation
        if operation == "+":
            prev_start = start - number
            prev_end = end - number
        else:
            prev_start = number - end
            prev_end = number - start

        if "if" in instruction:
            comparison_operator = instruction[7]
            comparison_value = int(instruction[8])

            if comparison_operator == "<":

                # Instruction was executed
                a = prev_start
                b = min(prev_end, comparison_value - 1)

                if a <= b:
                    next_ranges.append((a, b))

                # Instruction was skipped
                a = max(start, comparison_value)
                b = end

                if a <= b:
                    next_ranges.append((a, b))

            elif comparison_operator == ">":

                # Instruction was executed
                a = max(prev_start, comparison_value + 1)
                b = prev_end

                if a <= b:
                    next_ranges.append((a, b))

                # Instruction was skipped
                a = start
                b = min(end, comparison_value)

                if a <= b:
                    next_ranges.append((a, b))

        else:
            next_ranges.append((prev_start, prev_end))

    possible_ranges = merge_ranges(next_ranges)

    if index % 100 == 0:
        print(f"Progress: {index}/{len(lines)} | Ranges: {len(possible_ranges)}")

total = sum(end - start + 1 for start, end in possible_ranges)

print("Answer:", total)