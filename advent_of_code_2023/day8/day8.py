import numpy as np
def doPartOne():
    file = open("day8.txt", "r")
    lines = file.readlines()
    sequence = lines[0]
    left_right_map = {}
    for i in range(2, len(lines)):
        left_right = lines[i].split(" = ")[1]
        left = left_right[1] + left_right[2] + left_right[3]
        right = left_right[6] + left_right[7] + left_right[8]
        left_right_map[lines[i].split(" = ")[0]] = (left, right)
    idx = 0
    count = 0
    location = "AAA"
    while location != "ZZZ":
        count += 1
        if sequence[idx] == "L":
            location = left_right_map.get(location)[0]
        elif sequence[idx] == "R":
            location = left_right_map.get(location)[1]
        if (idx + 1 < len(sequence) - 1):
            idx += 1
        else:
            idx = 0
    return count
def doPartTwo():
    file = open("day8.txt", "r")
    lines = file.readlines()
    sequence = lines[0]
    left_right_map = {}
    starting_nodes = []
    ending_nodes = []
    for i in range(2, len(lines)):
        left_right = lines[i].split(" = ")[1]
        left = left_right[1] + left_right[2] + left_right[3]
        right = left_right[6] + left_right[7] + left_right[8]
        left_right_map[lines[i].split(" = ")[0]] = (left, right) 
        if lines[i].split(" = ")[0][2] == "A":
            starting_nodes.append(lines[i].split(" = ")[0])
        if lines[i].split(" = ")[0][2] == "Z":
            ending_nodes.append(lines[i].split(" = ")[0])
    cycle_lengths = []
    for node in starting_nodes:
        idx = 0
        count = 0
        while node not in ending_nodes:
            count += 1
            if sequence[idx] == "L":
                node = left_right_map.get(node)[0]
            elif sequence[idx] == "R":
                node = left_right_map.get(node)[1]
            if (idx + 1 < len(sequence) - 1):
                idx += 1
            else:
                idx = 0
        cycle_lengths.append(count)
    print(starting_nodes)
    print(ending_nodes)
    print(cycle_lengths)
    return np.lcm.reduce(cycle_lengths) # too lazy to write my own function


def locationsAllEndInZ(nodes):
    for node in nodes:
        if node[2] != "Z":
            return False
    return True

if __name__ == "__main__":
    print("Part One:", doPartOne())
    print("Part Two:", doPartTwo())