from functools import reduce

def parse_input(filename):
    with open(filename, 'r') as f:
        input = f.read()
    raw_ranges = input.split(',')
    ranges = []
    for range in raw_ranges:
        first, second = range.split('-')[0], range.split('-')[1]
        ranges.append((int(first), int(second)))
    return ranges

def factors(n):
    return set(reduce(
        list.__add__,
        ([i, n//i] for i in range(1, int(n**0.5) + 1) if n % i == 0)))

ranges = parse_input('day2.txt')
invalid_ids = set()
for start, end in ranges:
    for i in range(start, end + 1): # Inclusive of last number in range
        num_digits = len(str(i))
        i_factors = factors(num_digits)
        if len(i_factors) == 1: # 1 digit number
            continue
        i_factors.remove(num_digits) # Get rid of number itself
        for factor in i_factors:
            parts = [str(i)[j:j+factor] for j in range(0, len(str(i)), factor)]
            if len(set(parts)) == 1:
                invalid_ids.add(i)
                break
print(sum(invalid_ids))