from copy import deepcopy
from functools import cache
def do_part_one():
    grid = make_grid("day12.txt")
    sum = 0
    for pair in grid:
        springs = [char for char in pair[0]]
        groupings = [int(num) for num in pair[1].split(",")]
        sum += find_num_combinations(springs, groupings)
    return sum
def find_num_combinations(springs, groupings):
    return check_combinations(springs, groupings, 0)
def check_combinations(springs, groupings, idx):
    if idx >= len(springs):
        if check_valid_arrangement(springs, groupings):
            return 1
        else:
            return 0
    elif springs[idx] == "." or springs[idx] == "#":
        return check_combinations(springs, groupings, idx + 1)
    elif springs[idx] == "?":
        new_spring1 = deepcopy(springs)
        new_spring1[idx] = "#"
        new_spring2 = deepcopy(springs)
        new_spring2[idx] = "."
        return check_combinations(new_spring1, groupings, idx + 1) + check_combinations(new_spring2, groupings, idx + 1)

def check_valid_arrangement(springs, groupings):
    current_group = 0
    current_groupings = deepcopy(groupings)
    for char in springs:
        if char == "#":
            current_group += 1
        elif char == ".":
            if current_group == 0:
                continue
            else:
                if len(current_groupings) == 0 or current_group != current_groupings[0]:
                    return False
                if current_group == current_groupings[0]:
                    current_groupings.pop(0)
                current_group = 0
    if current_group > 0:
        if len(current_groupings) == 0 or current_group != current_groupings[0]:
            return False
        if current_group == current_groupings[0]:
            current_groupings.pop(0)
    if len(current_groupings) == 0:
        return True
    return False



def make_grid(filename):
    file = open(filename, "r")
    grid = [line.replace("\n", "").split(" ") for line in file.readlines()]
    return grid
@cache
def recurse(lava, springs, result=0):
    if not springs:
        return "#" not in lava
    current, springs = springs[0], springs[1:]
    for i in range(len(lava) - sum(springs) - len(springs) - current + 1):
        if "#" in lava[:i]:
            break
        if (nxt := i + current) <= len(lava) and '.' not in lava[i : nxt] and lava[nxt : nxt + 1] != "#":
            result += recurse(lava[nxt + 1:], springs)
    return result

def do_part_two():
    with open("day12.txt", "r") as file:
        data = [x.split() for x in file.read().splitlines()]
        p2 = 0
        print(data)
        for e, (lava, springs) in enumerate(data):
            p2 += recurse("?".join([lava] * 5), springs * 5)
        return p2

if __name__ == "__main__":
    # print("Part One:", do_part_one())
    print("Part Two", do_part_two())