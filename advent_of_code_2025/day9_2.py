import shapely
from shapely import LineString, Point, Polygon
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

def find_biggest_area(coords):
    max_area = 0
    area_full = Polygon(coords)

    for i in range(len(coords)):
        coords_i = coords[i]
        for j in range(1, len(coords)):

            coords_j = coords[j]
            area_partly = Polygon([(coords_i[0],coords_j[1]), (coords_j[0], coords_j[1]), (coords_j[0],coords_i[1]), (coords_i[0],coords_i[1]) ])

            if shapely.within(area_partly,area_full):
                temp = find_area(coords_i, coords_j)
                if max_area < temp:
                    max_area = temp
    return max_area
print(find_biggest_area(data))