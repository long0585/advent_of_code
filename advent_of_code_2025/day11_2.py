from functools import lru_cache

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

@lru_cache(maxsize=None)
def dfs(word, dac_yet=False, fft_yet=False):
    if word == 'out' and dac_yet and fft_yet:
        return 1
    elif word == 'out':
        return 0
    else:
        total = 0
        for adj in outputs[word]:
            total += dfs(adj, word=='dac' or dac_yet, word=='fft' or fft_yet)
        return total
    
print(dfs('svr'))