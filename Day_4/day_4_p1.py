with open("./day_4.txt") as file: 
    lines = file.read().strip().split("\n")

total = 0

for barcode in lines:

    instructionCount = 1

    # Main Algorithm Idea:
    # Find the minimum instruction count candidate and work up if that count doesn't work
    # Use of the % operator to determine which slot to use for which index of the barcode
    # Treat ? as wild cards and ignore them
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

    total += instructionCount

print(total)

# Answer: 7979