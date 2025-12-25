instructions = []
with open('day1.txt', 'r') as f:
    lines = f.readlines()
    for line in lines:
        line = line.strip()
        instructions.append((line[0], int(line[1:])))
current_num = 50
zero_count = 0
# Couldn't get old strategy to work so just bruteforced it
for instruction in instructions:
    if instruction[0] == 'R':
        clicks_left = instruction[1]
        while clicks_left > 0:
            current_num += 1
            if current_num == 100:
                zero_count += 1
                current_num = 0
            clicks_left -= 1
    elif instruction[0] == 'L':
        clicks_left = instruction[1]
        while clicks_left > 0:
            current_num -= 1
            if current_num == 0:
                zero_count += 1
            if current_num == -1:
                current_num = 99
            clicks_left -= 1
    
print(zero_count)
