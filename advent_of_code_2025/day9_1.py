data = []
with open('day9.txt', 'r') as f:
    lines = [line.split() for line in f.readlines()]
    for line in lines:
        coords = line[0].split(',')
        data.append((int(coords[0]), int(coords[1])))
def find_area(p1, p2):
    dx = abs(p2[0] - p1[0]) + 1
    dy = abs(p2[1] - p1[1]) + 1
    return dx * dy

largest_area = 0
for i in range(len(data)):
    for j in range(i + 1, len(data)):
        area = find_area(data[i], data[j])
        if area > largest_area:
            largest_area = area
print(largest_area)