import numpy as np
from scipy.linalg import lu
from scipy.optimize import milp, LinearConstraint, Bounds
def parse_input(filename):
    lights = []
    joltages = []
    buttons = []
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f.readlines()]
    for line in lines:
        line_buttons = []
        bracket_start, bracket_end = line.find('['), line.find(']')
        lights.append(line[bracket_start + 1:bracket_end])
        joltage_start, joltage_end = line.find('{'), line.find('}')
        joltages.append([int(j) for j in line[joltage_start + 1:joltage_end].split(',')])
        button = []
        for char in line[bracket_end + 1:joltage_start]:
            if char == ')':
                line_buttons.append(button)
                button = []
            elif char.isdigit():
                button.append(int(char))
        buttons.append(line_buttons)
    return lights, buttons, joltages      

def get_bit_vector(button, size):
    bit_array = []
    for i in range(size):
        if i in button:
            bit_array.append(1)
        else:
            bit_array.append(0)
    bit_vector = np.array(bit_array)
    return bit_vector

def get_bit_matrix(buttons, size):
    bit_vectors = []
    for button in buttons:
        vec = get_bit_vector(button, size)
        bit_vectors.append(vec)
    bit_matrix = np.stack(bit_vectors, axis=1)
    return bit_matrix

def min_presses_milp(target, buttons):
    A = get_bit_matrix(buttons, len(target))
    b = np.array(target, dtype=int)

    # Objective: minimize sum(x)
    c = np.ones(len(buttons))
    # Constraints: A x = b
    constraints = LinearConstraint(A, lb=b, ub=b)
    # Bounds: x >= 0
    bounds = Bounds(lb=np.zeros(len(buttons)), ub=np.full(len(buttons), np.inf))
    # Integrality: all variables integer
    integrality = np.ones(len(buttons), dtype=int)

    res = milp(c=c, constraints=constraints, bounds=bounds, integrality=integrality)

    if not res.success:
        raise RuntimeError(f"MILP failed: {res.message}")

    # res.x is the optimal button press counts
    x = np.round(res.x).astype(int)
    return int(x.sum()), x

if __name__ == "__main__":
    lights, buttons, joltages = parse_input('day10.txt')
    sum = 0
    for i in range(len(joltages)):
        presses, _ = min_presses_milp(joltages[i], buttons[i])
        sum += presses
    print(sum)