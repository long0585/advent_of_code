grid = []
with open('day4.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines()]
    for line in lines:
        grid_row = []
        for i in range(len(line)):
            grid_row.append(line[i])
        grid.append(grid_row)
directions = [(0, 1), (0, -1), (1, 1), (1, -1), (1, 0), (-1, 0), (-1, -1), (-1, 1)]
accessible_rolls = 0
while True:
    current_rolls = accessible_rolls
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == '@':
                adjacent_count = 0
                for dr, dc in directions:
                    new_row, new_col = row + dr, col + dc
                    if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[row]):
                        if grid[new_row][new_col] == '@' or grid[new_row][new_col] == 'x': 
                            adjacent_count += 1
                if adjacent_count < 4:
                    accessible_rolls += 1
                    grid[row][col] = 'x' # Mark for removal at next stage
    # After full loop, remove all rolls marked for removal
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == 'x':
                grid[row][col] = '.'
    if accessible_rolls == current_rolls: # If no change, done
        break
print(accessible_rolls)