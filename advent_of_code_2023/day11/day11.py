import queue
import time
def do_part_one():
    grid = make_grid("day11.txt")
    galaxies = find_galaxies(grid)
    sum = 0
    for i in range(len(galaxies)):
        for j in range(i + 1, len(galaxies)):
            sum += get_shortest_distance(grid, galaxies[i][0], galaxies[i][1], galaxies[j][0], galaxies[j][1])
    return sum

def make_grid(filename):
    # Create grid without adjusting columns for space expansion
    file = open(filename, "r")
    grid = []
    for line in file.readlines():
        row = []
        for char in line:
            if char != "\n":
                row.append(char)
        if "#" not in row:
            grid.append(row)
        grid.append(row)
    # Now adjust grid columns to include space expansion
    row_added = False
    for col in range(len(grid[0])):
        if row_added:
            row_added = False
            continue
        for row in range(len(grid)):
            if grid[row][col] == "#":
                break
            elif row == len(grid) - 1:
                add_column(grid, col)
                row_added = True
            else:
                continue
    return grid
    
def add_column(grid, col):
    for row in range(len(grid)):
        grid[row].insert(col, ".")
def make_grid_part_two(filename):
    file = open(filename, "r")
    grid = []
    empty_rows = []
    empty_cols = []
    lines = file.readlines()
    row_num = 0
    for line in lines:
        row_num += 1
        row = []
        for char in line:
            if char != "\n":
                row.append(char)
        if "#" not in row:
            empty_rows.append(row_num - 1)
        grid.append(row)
    for col in range(len(grid[0])):
        if all([grid[row][col] == "." for row in range(len(grid))]):
            empty_cols.append(col)
    return (grid, empty_rows, empty_cols)




def get_shortest_distance(grid, row1, col1, row2, col2):
    return (abs(row2 - row1) + abs(col2 - col1))

def get_neighbors(grid, row, col):
    neighbors = []
    if row - 1 >= 0:
        neighbors.append((row - 1, col))
    if row + 1 < len(grid):
        neighbors.append((row + 1, col))
    if col - 1 >= 0:
        neighbors.append((row, col - 1))
    if col + 1 < len(grid[0]):
        neighbors.append((row, col + 1))
    return neighbors

def find_galaxies(grid):
    galaxies = []
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == "#":
                galaxies.append((row, col))
    return galaxies

def get_shortest_distance_part_two(grid, row1, col1, row2, col2, empty_rows, empty_cols):
    inc_row_size = 0
    inc_col_size = 0
    for row in range(min(row1, row2), max(row1, row2)):
        if row in empty_rows:
            inc_row_size += 1
    for col in range(min(col1, col2), max(col1, col2)):
        if col in empty_cols:
            inc_col_size += 1
    return (abs(col2 - col1) + 999999*inc_col_size + abs(row2 - row1) + 999999*inc_row_size)

    
def do_part_two():
    grid, empty_rows, empty_cols = make_grid_part_two("day11.txt")
    galaxies = find_galaxies(grid)
    sum = 0
    for i in range(len(galaxies)):
        for j in range(i + 1, len(galaxies)):
            sum += get_shortest_distance_part_two(grid, galaxies[i][0], galaxies[i][1], galaxies[j][0], galaxies[j][1], empty_rows, empty_cols)
    return sum

if __name__ == "__main__":
    now = time.time()
    print(do_part_one())
    print(do_part_two())
    print(time.time() - now, "seconds")