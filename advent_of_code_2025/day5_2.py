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
        ranges.append([int(line.split('-')[0]), int(line.split('-')[1])])
    else: # Populate ids 
        ids.append(int(line))
ranges.sort(key=lambda x: (x[0], x[1]), reverse=False)
merged = []
for lo, hi in ranges:
    if not merged:
        merged.append([lo, hi])
        continue
    prev_lo, prev_hi = merged[-1]

    # Overlap or touch
    if lo <= prev_hi + 1:
        merged[-1][1] = max(prev_hi, hi)
    else:
        merged.append([lo, hi])
total_fresh = sum(hi - lo + 1 for lo, hi in merged)
print(total_fresh)