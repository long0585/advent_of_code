def parse_input(filename):
    with open(filename, 'r') as f:
        input = f.read()
    raw_ranges = input.split(',')
    ranges = []
    for range in raw_ranges:
        first, second = range.split('-')[0], range.split('-')[1]
        ranges.append((int(first), int(second)))
    return ranges

ranges = parse_input('day2.txt')
invalid_ids = []
for start, end in ranges:
    for i in range(start, end + 1): # Inclusive of last number in range
        num_digits = len(str(i))
        if num_digits % 2 == 0: # Must have even number of digits (can't split 101 into two)
            str_i = str(i)
            half = num_digits // 2
            first_half, second_half = str_i[:half], str_i[half:]
            if first_half == second_half:
                invalid_ids.append(i)
print(sum(invalid_ids))