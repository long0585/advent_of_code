def parse_file(filename):
  with open(filename, "r") as f:
    lines = f.readlines()
    arr = [[0 for i in range(len(lines[0]) - 1)] for j in range(len(lines))]
    for row in range(len(lines)):
      for col in range(len(lines[row])):
        if lines[row][col] != "\n":
          arr[row][col] = lines[row][col]
  return arr

def move(new_grid):
  grid = new_grid
  directions = {"^": (-1, 0), ">": (0, 1), "v": (1, 0), "<": (0, -1)}
  for row in range(len(grid)):
    for col in range(len(grid[row])):
      if grid[row][col] == "^":
        curr = (row, col)
  new_loc = (curr[0] - 1, curr[1])
  while True:
    dir = directions[grid[curr[0]][curr[1]]]
    new_loc = (curr[0] + dir[0], curr[1] + dir[1])
    if not (new_loc[0] >= 0 and new_loc[0] < len(grid) and new_loc[1] >= 0 and new_loc[1] < len(grid[0])):
      grid[curr[0]][curr[1]] = "X"
      break
    if grid[new_loc[0]][new_loc[1]] == "." or grid[new_loc[0]][new_loc[1]] == "X":
      grid[new_loc[0]][new_loc[1]] = grid[curr[0]][curr[1]]
      grid[curr[0]][curr[1]] = "X"
      curr = new_loc
    elif grid[new_loc[0]][new_loc[1]] == "#":
      if grid[curr[0]][curr[1]] == "<":
        grid[curr[0]][curr[1]] = "^"
      elif grid[curr[0]][curr[1]] == "^":
        grid[curr[0]][curr[1]] = ">"
      elif grid[curr[0]][curr[1]] == ">":
        grid[curr[0]][curr[1]] = "v"
      elif grid[curr[0]][curr[1]] == "v":
        grid[curr[0]][curr[1]] = "<"
  return grid

def print_grid(grid):
  for row in grid:
    print(row)
  print()

def count_x(grid):
  count = 0
  for row in range(len(grid)):
    for col in range(len(grid[row])):
      if grid[row][col] == "X":
        count += 1
  return count

if __name__ == "__main__":
  grid = move(parse_file("day6.txt"))
  print(count_x(grid))
