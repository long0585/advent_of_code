grid = []
start_location: int
with open('day7.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines()]
    for line in lines:
        row = []
        for i in range(len(line)):
            row.append(line[i])
            if line[i] == 'S':
                start_location = (lines.index(line), i)
        grid.append(row)
grid[start_location[0] + 1][start_location[1]] = '|'
count = 0
for row in range(len(grid) - 1): # Skip last row
    for col in range(len(grid[row])):
        if grid[row][col] == '|':
            if grid[row+1][col] == '.': # Just move down
                grid[row+1][col] = '|'
            elif grid[row+1][col] == '^':
                grid[row+1][col+1] = '|'
                grid[row+1][col-1] = '|'
                count += 1
print(count)