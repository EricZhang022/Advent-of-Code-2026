with open("./day_3.txt") as file:
    grid = file.read().strip().split("\n")

n = len(grid)
m = len(grid[0])

# Function to check if a position is within the boundaries of the grid
def check_in_grid(i, j):
    return 0 <= i < n and 0 <= j < m

# Function to count the number of squares it can make for a specific position on the grid
def count_squares(ii, jj):
    squares = 0

    for dr in range(1, n):
        for dc in range(m):
            count = 0
            if check_in_grid(ii + dr, jj + dc) and grid[ii + dr][jj + dc] == '#':
                count += 1
            if check_in_grid(ii + dc, jj - dr) and grid[ii + dc][jj - dr] == '#':
                count += 1
            if check_in_grid(ii + dr + dc, jj + dc - dr) and grid[ii + dr + dc][jj + dc - dr] == '#':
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

# Answer: 1317
