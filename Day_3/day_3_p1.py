with open("./day_3.txt") as file:
    grid = file.read().strip().split("\n")

n = len(grid)
m = len(grid[0])

# Function to count the number of squares it can make for a specific position on the grid
def count_squares(ii, jj):
    boundary = min(n - ii, m - jj)

    squares = 0

    for i in range(1, boundary):
        count = 0
        if grid[ii][jj + i] == '#':
            count += 1
        if grid[ii + i][jj] == '#':
            count += 1
        if grid[ii + i][jj + i] == '#':
            count += 1
        if count == 3:
            squares += 1

    return squares

total_squares = 0

for i in range(n):
    for j in range(m):
        if grid[i][j] == '#':
            total_squares += count_squares(i, j)

print(total_squares)

# Answer: 294
