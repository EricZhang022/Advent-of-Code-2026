with open("./day_4.txt") as file: 
    barcode = file.read().strip().replace("\n", "")

instructionCount = 1

# Same algorithm as part 1, we just removed the new lines within the input
while True:
    idx = 0
    slots = [None] * instructionCount
    while idx < len(barcode):
        color = barcode[idx]
        slotNum = idx % instructionCount

        if color == '?':
            idx += 1
            continue
        elif slots[slotNum] is None:
            slots[slotNum] = color
        elif slots[slotNum] != color:
            break

        idx += 1

    if idx == len(barcode):
        break
    else:
        instructionCount += 1

print(instructionCount)

# Answer: 1724