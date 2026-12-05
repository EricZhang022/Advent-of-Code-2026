with open("./day_2.txt") as file:
    line = file.read().strip()

from collections import defaultdict

instructions = defaultdict(int)

for color in line:
    instructions[color] += 1

# Optimize the distance using this order of colors
order = "rvbgyo"

count = total = 0

for color in order:

    # Subtract 1 for the first jump using that color
    if count >= 1:
        total += instructions[color] * 6 - 1
    else:
        total += instructions[color] * 6

    count += 1

print(total)

# Answer: 5575