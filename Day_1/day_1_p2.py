with open("./day_1.txt") as file:
    lines = file.read().strip().split("\n")

from collections import defaultdict

counter = defaultdict(int)

for line in lines:
    num = int(line)
    counter[num] += 1

# Sort the dictionary by bottom 3
bottom_3 = sorted(counter.items(), key=lambda x: x[1])[:3]

res = 1

for i in bottom_3:
    res *= i[0] # Grabs only the number not how many times it appears

print(res)

# Answer: 163021374