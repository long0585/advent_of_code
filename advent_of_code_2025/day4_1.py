with open('day4.txt', 'r') as f:
    grid = [line.strip() for line in f.readlines()]
directions = [(0, 1), (0, -1), (1, 1), (1, -1), (1, 0), (-1, 0), (-1, -1), (-1, 1)]
accessible_rolls = 0
for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == '@':
            adjacent_count = 0
            for dr, dc in directions:
                new_row, new_col = row + dr, col + dc
                if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[row]):
                    if grid[new_row][new_col] == '@':
                        adjacent_count += 1
            if adjacent_count < 4:
                accessible_rolls += 1
print(accessible_rolls)