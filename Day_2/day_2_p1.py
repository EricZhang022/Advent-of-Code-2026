with open("./day_2.txt") as file:
    line = file.read().strip()

total = 0

colors = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

for color in line:

    # Calculate the distance using math
    distance = (colors[color] - (total % 6)) % 6

    if distance == 0:
        distance = 6

    total += distance 

print(total)

# Answer: 3268