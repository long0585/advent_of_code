data = []
with open('day6.txt', 'r') as f:
    lines = [line.split() for line in f.readlines()]
problems = []
for i in range(len(lines[0])): # Loop over length of each list
    problem = []
    for j in range(len(lines)): # Loop over number of lists
        if j == len(lines) - 1: # Last list containing operations
            problem.append(lines[j][i])
        else: # Digits
            problem.append(int(lines[j][i]))
    problems.append(problem)

total = 0
for p in problems:
    operation = p[-1]
    if operation == '+': 
        total += sum(p[:-1])
    elif operation == '*':
        total += p[0]*p[1]*p[2]*p[3]
print(total)