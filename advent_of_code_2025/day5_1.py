with open('day5.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines()]
reached_blankline = False
ranges = []
ids = []
num_fresh = 0
for line in lines:
    if line == '':
        reached_blankline = True
        continue
    if not reached_blankline: # Populate ranges
        ranges.append((int(line.split('-')[0]), int(line.split('-')[1])))
    else: # Populate ids 
        ids.append(int(line))
for id in ids:
    for low, high in ranges:
        if low <= id and high >= id:
            num_fresh += 1
            break
print(num_fresh)