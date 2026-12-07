with open("inputday5.txt", "r", encoding="utf-8-sig") as file:
    buttons = [token[1:-1] for token in file.read().split()]
    print(buttons)


def press(value, button):
    if button.startswith("*"):
        return value * int(button[1:])

    if button.startswith("/"):
        return value // int(button[1:])

    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))

    if button == "oct":
        return int(format(value, "o"))

    if button == "bksp":
        return value // 10

    # A plain number button appends its digits.
    return int(str(value) + button)


current = {0}
seen = {0}

while current:
    next_values = set()

    for value in current:
        for button in buttons:
            result = press(value, button)
            if result <= 9999 and result not in seen:
                next_values.add(result)


    current = next_values
    seen.update(current)

print(f"Sum: {sum(seen)}")