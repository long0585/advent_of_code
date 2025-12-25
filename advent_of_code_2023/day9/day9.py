def doPartOne():
    file = open("day9.txt", "r")
    lines = file.readlines()
    extrapolations = []
    for line in lines:
        history = line.split(" ")
        if "\n" in history[len(history) - 1]:
            history[len(history) - 1] = history[len(history) - 1].replace("\n", "")
        for num in history:
            history[history.index(num)] = int(history[history.index(num)])
        sequences = getSequences(history)
        extrapolations.append(exrapolateValue(sequences))
    return sum(extrapolations)
def doPartTwo():
    file = open("day9.txt", "r")
    lines = file.readlines()
    extrapolations = []
    for line in lines:
        history = line.split(" ")
        if "\n" in history[len(history) - 1]:
            history[len(history) - 1] = history[len(history) - 1].replace("\n", "")
        for num in history:
            history[history.index(num)] = int(history[history.index(num)])
        sequences = getSequences(history)
        extrapolations.append(extrapolate_prev_value(sequences))
    return sum(extrapolations)

def getSequences(history):
    sequences = []
    sequences.append(history)
    new_sequence = history
    while not all([num == 0 for num in new_sequence]):
        new_sequence = []
        for i in range(1, len(sequences[len(sequences) - 1])):
            difference = sequences[len(sequences) - 1][i] - sequences[len(sequences) - 1][i - 1]
            new_sequence.append(difference)
        sequences.append(new_sequence)
    return sequences
def exrapolateValue(sequences):
    value = 0
    for sequence in reversed(sequences):
        value += sequence[len(sequence) - 1]
    return value
def extrapolate_prev_value(sequences):
    value = 0
    for sequence in reversed(sequences):
        value = sequence[0] - value
    return value


if __name__ == "__main__":
    print("Part One:", doPartOne())
    print("Part Two:", doPartTwo())