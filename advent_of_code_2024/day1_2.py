def hawktuah(filename):
  file = open(filename, "r")
  lines = file.readlines()
  sum = 0
  list1 = [int(line.split()[0]) for line in lines]
  list2 = [int(line.split()[1]) for line in lines]
  for i in range(len(list1)):
    sum += list1[i] * list2.count(list1[i])
  return sum

if __name__ == "__main__":
  print(hawktuah("day1.txt"))