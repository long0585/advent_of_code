def make_array():
  with open("day4.txt", "r") as f:
    lines = f.readlines()
    arr = [[0 for i in range(len(lines[0]) - 1)] for j in range(len(lines))]
    for i in range(len(lines)):
      for j in range(len(lines[i])):
        if j == len(lines[i]) - 1 and i == len(lines) - 1:
          arr[i][j] = lines[i][j]
        elif j != len(lines[i]) - 1:
          arr[i][j] = lines[i][j]
  return arr

def print_array():
  for line in make_array():
    print(line)
    print()

def search(arr):
  sum = 0
  for i in range(len(arr)):
    for j in range(len(arr[i])):
      if arr[i][j] == "A":
        sum += find_word(arr, i, j)
  return sum

def find_word(arr, row, col):
  count = 0
  northeast = (-1, 1)
  northwest = (-1, -1)
  southeast = (1, 1)
  southwest = (1, -1)
  if (((find_letter(arr, "M", row, col, northeast) and find_letter(arr, "S", row, col, southwest))
      or (find_letter(arr, "M", row, col, southwest) and find_letter(arr, "S", row, col, northeast)))
      and ((find_letter(arr, "M", row, col, northwest) and find_letter(arr, "S", row, col, southeast))
      or (find_letter(arr, "M", row, col, southeast) and find_letter(arr, "S", row, col, northwest)))):
    count += 1
  return count

def find_letter(arr, letter, row, col, direction):
  if (row + direction[0] < 0 or row + direction[0] >= len(arr)
      or col + direction[1] >= len(arr[row]) or col + direction[1] < 0): # Bounds check
    return False
  if arr[row + direction[0]][col + direction[1]] == letter:
    return True
  return False


if __name__ == "__main__":
  print(search(make_array()))