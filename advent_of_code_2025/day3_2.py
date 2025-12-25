def find_largest(battery: list, leave_out: int):
    numbers = [int(battery[i]) for i in range(len(battery) - leave_out)]
    num = max(numbers)
    if leave_out == 0:
        return str(num)
    index = numbers.index(num)
    battery_left = battery[index + 1:]
    return str(num) + find_largest(battery_left, leave_out - 1)

with open('day3.txt', 'r') as f:
    batteries = [line.strip() for line in f.readlines()]
sum = 0
for battery in batteries:
    joltage = int(find_largest(battery, 11))
    sum += joltage
print(sum)