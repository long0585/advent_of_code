import queue

def parse_file():
  rules = []
  updates = []
  with open("day5.txt", "r") as f:
    lines = f.readlines()
    reached_split = False
    for line in lines:
      if line == "\n":
        reached_split = True
        continue
      if not reached_split:
        rules.append((int(line.split("|")[0]), int(line.split("|")[1])))
      else:
        updates.append([int(x) for x in line.split(",")])
  return rules, updates

def print_rules(rules):
  for rule in rules:
    print(rule)
    print()

def print_updates(updates): # No duplicate numbers in each update, all updates odd length
  for update in updates:
    print(update)
    print()

def is_valid_update(update, rules):
  while len(update) > 1:
    num = update.pop(0)
    for x, y in rules:
      if num == y and x in update:
        return False
  return True
        
def get_sum(updates):
  sum = 0
  for update in updates:
    sum += update[int(len(update) / 2)]
  return sum

if __name__ == "__main__":
  rules, updates = parse_file()
  correct_updates = []
  sum = 0
  for update in updates:
    if is_valid_update(update.copy(), rules):
      correct_updates.append(update)
  print(get_sum(correct_updates))

