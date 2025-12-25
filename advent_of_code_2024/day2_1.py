def hawktuah(filename):
  file = open(filename, "r")
  sum = 0
  for line in file.readlines():
    levels = line.split()
    increasing = False
    for i in range(len(levels) - 1):
      x = int(levels[i])
      y = int(levels[i+1])
      if i == 0:
        increasing = True if y > x else False
      else:
        if (y > x and not increasing) or (y < x and increasing):
          break
      if abs(x - y) < 1 or abs(x - y) > 3:
        break
      if i == len(levels) - 2:
        sum += 1
  return sum

if __name__ == "__main__":
  print(hawktuah("day2.txt"))