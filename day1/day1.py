import math
import os
from collections import Counter

print(os.getcwd())
common_id = []

input_list = []
with open("./inputDay1.txt", "r") as file:
    for line in file:
        input_list.append(line.strip('\n'))

top_three = Counter(input_list).most_common(3)
# print(top_three)
top_three_formatted = list(map(lambda x: x[0], top_three))
# print(top_three_formatted)
top_three_formatted = [int(item) for item in top_three_formatted]
print(top_three_formatted)

total = math.prod(top_three_formatted)
print(total)
