with open('day7.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines()]
beams = [0] * len(lines[0])
beams[lines[0].find("S")] = 1
def count_beams():
    for line in lines[2::2]:
        pos = -1
        while (pos := line.find("^", pos + 1)) != -1:
            if (count := beams[pos]):
                beams[pos]    = 0
                beams[pos-1] += count
                beams[pos+1] += count
    return sum(beams)
print(count_beams())