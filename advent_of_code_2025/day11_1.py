outputs = {}
visited = {}
with open('day11.txt', 'r') as f:
    lines = [line.replace('\n', '').split(': ') for line in f.readlines()]
for line in lines:
    key = line[0]
    outputs[key] = []
    visited[key] = False
    for word in line[1].split():
        outputs[key].append(word)

def dfs(word):
    if word == 'out':
        return 1
    else:
        return sum([dfs(adj) for adj in outputs[word]])
    
print(dfs('you'))