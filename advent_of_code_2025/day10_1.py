import numpy as np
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

def get_light_pattern(button_matrix, button_vec):
    light = ""
    result = np.matmul(button_matrix, button_vec)
    for element in result:
        if element.item() % 2 == 1:
            light += '#'
        else:
            light += '.'
    return light

def find_fewest_buttons(target_light, buttons):
    button_matrix = get_bit_matrix(buttons, len(target_light))
    fewest_ones = float('inf')
    best_vec = None
    for i in range(pow(2, len(buttons))):
        num_ones = 0
        binary_digits = []
        binary_str = f"{i:0{len(buttons)}b}"
        for char in binary_str:
            if int(char) == 1:
                num_ones += 1
            binary_digits.append(int(char))
        button_vec = np.vstack(np.array(binary_digits))
        if target_light == get_light_pattern(button_matrix, button_vec):
            if num_ones < fewest_ones:
                fewest_ones = num_ones
                best_vec = button_vec
    return fewest_ones



if __name__ == "__main__":
    lights, buttons, joltages = parse_input('day10.txt')
    sum = 0
    for i in range(len(lights)):
        sum += find_fewest_buttons(lights[i], buttons[i])
    print(sum)