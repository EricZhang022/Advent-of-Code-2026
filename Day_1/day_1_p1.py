with open("./day_1.txt") as file:
    lines = file.read().strip().split("\n")

from collections import defaultdict

counter = defaultdict(int)

for line in lines:
    num = int(line)
    counter[num] += 1

# Sort the dictionary by top 3
top_3 = sorted(counter.items(), key=lambda x: x[1], reverse=True)[:3]

res = 1

for i in top_3:
    res *= i[0] # Grabs only the number not how many times it appears

print(res)

# Answer: 57062816