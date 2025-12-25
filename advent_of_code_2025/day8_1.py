import math

data = []
with open('day8.txt', 'r') as f:
    lines = [line.split() for line in f.readlines()]
    for line in lines:
        coords = line[0].split(',')
        data.append((int(coords[0]), int(coords[1]), int(coords[2])))

def get_distance(p1, p2):
    d_x = math.pow((p2[0] - p1[0]), 2)
    d_y = math.pow((p2[1] - p1[1]), 2)
    d_z = math.pow((p2[2] - p1[2]), 2)
    return math.sqrt(d_x + d_y + d_z)

pairs = []
for i in range(len(data)):
    for j in range(i + 1, len(data)):
        dist = get_distance(data[i], data[j])
        pairs.append((data[i], data[j], dist))
pairs.sort(key=lambda x: x[2])
circuits = []
def get_circuit(circuits, p):
    for circuit in circuits:
        if p in circuit:
            return circuit
    return None
for i in range(1000):
    p1 = pairs[i][0]
    p2 = pairs[i][1]
    p1_circuit = get_circuit(circuits, p1)
    p2_circuit = get_circuit(circuits, p2)
    if p1_circuit and p2_circuit:
        if p1_circuit == p2_circuit:
            continue
        circuits.remove(p1_circuit)
        circuits.remove(p2_circuit)
        new_set = p1_circuit.union(p2_circuit)
        circuits.append(new_set)
    elif p1_circuit:
        p1_circuit.add(p2)
    elif p2_circuit:
        p2_circuit.add(p1)
    else:
        new_set = set()
        new_set.add(p1)
        new_set.add(p2)
        circuits.append(new_set)
lengths = []
for c in circuits:
    lengths.append(len(c))
lengths.sort(reverse=True)
print(lengths[0]*lengths[1]*lengths[2])