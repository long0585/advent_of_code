def hawktuah(filename):
  file = open(filename, "r")
  sum = 0
  for line in file.readlines():
    levels = [int(x) for x in line.split()]
    if check_levels(levels):
      sum += 1
    else: 
      for i in range(len(levels)):
        levels_copy = levels.copy()
        levels_copy.pop(i)
        if check_levels(levels_copy):
          sum += 1
          break
  return sum

def check_levels(levels):
  print(levels)
  for i in range(len(levels) - 1):
    x = levels[i]
    y = levels[i + 1]
    increasing = True if levels[1] > levels[0] else False
    if ((y > x and not increasing) or (y < x and increasing)) or (abs(x - y) < 1 or abs(x - y) > 3):
      return False
  return True

if __name__ == "__main__":
  print(hawktuah("day2.txt"))