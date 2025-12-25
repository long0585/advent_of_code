with open('day3.txt', 'r') as f:
    batteries = [line.strip() for line in f.readlines()]
sum = 0
for battery in batteries:
    numbers = [int(battery[i]) for i in range(len(battery) - 1)] # Exclude last digit
    first_num = max(numbers)
    first_index = numbers.index(first_num)
    second_numbers = [int(battery[i]) for i in range(first_index + 1, len(battery))]
    second_num = max(second_numbers)
    joltage = int(str(first_num) + str(second_num))
    sum += joltage
print(sum)