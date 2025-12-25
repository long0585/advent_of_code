import queue
VERTICAL = "|"
HORIZONTAL = "-"
NORTH_EAST = "L"
NORTH_WEST = "J"
SOUTH_EAST = "F"
SOUTH_WEST = "7"
START = "S"
GROUND = "."

def doPartOne():
    grid = make_grid("day10.txt")
    for row in grid:
        if START in row:
            start_row = grid.index(row)
            start_col = row.index(START)
    return do_BFS(grid, start_row, start_col)

def do_BFS(grid, start_row, start_col):
    q = queue.Queue()
    max_steps = -1
    q.put(((start_row, start_col), 0))
    visited = [(start_row, start_col)]
    while not q.empty():
        v = q.get()
        if v[1] > max_steps:
            max_steps = v[1]
        for neighbor in get_neighbors(grid, v[0][0], v[0][1]):
            if neighbor not in visited:
                q.put((neighbor , v[1] + 1))
                visited.append(neighbor)
    return max_steps

def get_neighbors(grid, row, col):
    neighbors = []
    if grid[row][col] == START or grid[row][col] == SOUTH_WEST:
        if col - 1 >= 0:
            neighbors.append((row, col - 1))
        if row + 1 < len(grid):
            neighbors.append((row + 1, col))
    elif grid[row][col] == VERTICAL:
        if row + 1 < len(grid):
            neighbors.append((row + 1, col))
        if row - 1 >= 0:
            neighbors.append((row - 1, col))
    elif grid[row][col] == HORIZONTAL:
        if col + 1 < len(grid[row]):
            neighbors.append((row, col + 1))
        if col - 1 >= 0:
            neighbors.append((row, col - 1))
    elif grid[row][col] == NORTH_EAST:
        if row - 1 >= 0:
            neighbors.append((row - 1, col))
        if col + 1 < len(grid[row]):
            neighbors.append((row, col + 1))
    elif grid[row][col] == NORTH_WEST:
        if row - 1 >= 0:
            neighbors.append((row - 1, col))
        if col - 1 >= 0:
            neighbors.append((row, col - 1))
    elif grid[row][col] == SOUTH_EAST:
        if row + 1 < len(grid):
            neighbors.append((row + 1, col))
        if col + 1 < len(grid[row]):
            neighbors.append((row, col + 1))
    return neighbors
def get_vertices(grid, start_row, start_col):
    q = queue.Queue()
    q.put((start_row, start_col - 1)) # Begin with the next element rather than the start
    visited = [(start_row, start_col), (start_row, start_col - 1)]
    while not q.empty():
        v = q.get()
        for neighbor in get_neighbors(grid, v[0], v[1]):
            if neighbor not in visited:
                q.put(neighbor)
                visited.append(neighbor)
    return visited
            

def doPartTwo():
    grid = make_grid("day10.txt")
    for row in grid:
        if START in row:
            start_row = grid.index(row)
            start_col = row.index(START)
    vertices = get_vertices(grid, start_row, start_col)
    return get_num_interior_points(shoelace_formula(vertices), len(vertices))

def shoelace_formula(vertices):
    area = 0
    for i in range(len(vertices)):
        if i == len(vertices) - 1:
            area += vertices[i][0] * vertices[0][1] - vertices[0][0] * vertices[i][1]
        else:
            area += vertices[i][0] * vertices[i + 1][1] - vertices[i + 1][0] * vertices[i][1]
    return area / 2
def get_num_interior_points(area, num_vertices):
    return (area + 1 - num_vertices / 2)


def make_grid(filename):
    file = open(filename, "r")
    grid = []
    for line in file.readlines():
        row = []
        for char in line:
            if char != "\n":
                row.append(char)
        grid.append(row)
    return grid

if __name__ == "__main__":
    print("Part One:", doPartOne())
    print("Part Two:", doPartTwo())