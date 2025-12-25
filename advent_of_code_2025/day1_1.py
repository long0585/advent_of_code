import sys

instructions = []
with open('day1.txt', 'r') as f:
    lines = f.readlines()
    for line in lines:
        line = line.strip()
        instructions.append((line[0], int(line[1:])))
current_num = 50
zero_count = 0
for instruction in instructions:
    if instruction[0] == 'R':
        current_num += instruction[1]
        while current_num > 99:
            current_num = current_num - 100
    elif instruction[0] == 'L':
        current_num -= instruction[1]
        while current_num < 0:
            current_num = 100 + current_num
    print(current_num)
    if current_num == 0:
        zero_count += 1
print("part 1 answer: " + str(zero_count))
