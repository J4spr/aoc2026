import math
from collections import Counter

with open("./inputDay1.txt", "r", encoding="utf-8-sig") as file:
    input_list = [int(line.strip()) for line in file if line.strip()]

least_common = [value for value, count in Counter(input_list).most_common()[:-4:-1]]
print(least_common)

total = math.prod(least_common)
print(total)
