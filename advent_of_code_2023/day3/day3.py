def doPartOne(filename):
    file = open(filename, "r")
    lines = file.readlines()
    schematic = [[0 for x in range(len(lines[0]) - 1)] for y in range(len(lines))] # Each line ends in whitespace
    for row in range(len(lines)):
        for col in range(len(lines[0]) - 1):
            schematic[row][col] = lines[row][col]
    numbers = findNumbersPartOne(schematic)
    sum = 0
    for number in numbers:
        sum += int(number)
    print("Part One:", sum)

def doPartTwo(filename):
    file = open(filename, "r")
    lines = file.readlines()
    schematic = [[0 for x in range(len(lines[0]) - 1)] for y in range(len(lines))] # Each line ends in whitespace
    stars = [[0 for x in range(len(lines[0]) - 1)] for y in range(len(lines))]
    for row in range(len(lines)):
        for col in range(len(lines[0]) - 1):
            schematic[row][col] = lines[row][col]
    starCount = 0
    for row in range(len(lines)):
        for col in range(len(lines[0]) - 1):
            if lines[row][col] == "*":
                starCount += 1
                stars[row][col] = starCount
    possibleNumbers = findNumbersPartTwo(schematic, stars)
    gears = []
    for i in range(len(possibleNumbers)):
        for j in range(i + 1, len(possibleNumbers)):
            if possibleNumbers[i][1] == possibleNumbers[j][1]:
                gears.append(int(possibleNumbers[i][0]) * int(possibleNumbers[j][0]))
    sum = 0
    for gear in gears:
        sum += gear
    print("Part Two:", sum)


def findNumbersPartOne(schematic):
    numbers = []
    for row in range(len(schematic)):
        prevChar = "."
        currentNumber = ""
        isSymbol = False
        for col in range(len(schematic[0])):
            if schematic[row][col].isdigit():
                currentNumber += schematic[row][col]
                if checkSurroundingCharsForSymbols(schematic, row, col):
                    isSymbol = True
                if col == len(schematic[0]) - 1:
                    if isSymbol:
                        numbers.append(currentNumber)
            elif not schematic[row][col].isdigit() and prevChar.isdigit():
                if isSymbol:
                    numbers.append(currentNumber)
                currentNumber = ""
                isSymbol = False
            prevChar = schematic[row][col]
    return numbers
def findNumbersPartTwo(schematic, stars):
    possibleNumbers = []
    for row in range(len(schematic)):
        prevChar = "."
        currentNumber = ""
        isStar = False
        idxOfStar = -1
        for col in range(len(schematic[0])):
            if schematic[row][col].isdigit():
                currentNumber += schematic[row][col]
                areStars = checkSurroundingCharsForStars(schematic, row, col)
                if areStars != None:
                    idxOfStar = stars[areStars[0]][areStars[1]]
                    isStar = True
                if col == len(schematic[0]) - 1:
                    if isStar:
                        possibleNumbers.append((currentNumber, idxOfStar))
            elif not schematic[row][col].isdigit() and prevChar.isdigit():
                if isStar:
                    possibleNumbers.append((currentNumber, idxOfStar))
                currentNumber = ""
                isStar = False
                idxOfStar = -1
            prevChar = schematic[row][col]
    return possibleNumbers
def checkSurroundingCharsForStars(schematic, row, col):
    if row == 0:
        for c in range(col - 1, col + 2):
            for r in range(row, row + 2):
                if schematic[r][c] == "*":
                    return (r, c)
    elif col == 0:
        for c in range(col, col + 2):
            for r in range(row - 1, row + 2):
                if schematic[r][c] == "*":
                    return (r, c)
    elif row == len(schematic) - 1:
        for c in range(col - 1, col + 2):
            for r in range(row - 1, row):
                if schematic[r][c] == "*":
                    return (r, c)
    elif col == len(schematic[0]) - 1:
        for c in range(col - 1, col):
            for r in range(row - 1, row + 2):
                if schematic[r][c] == "*":
                    return (r, c)
    else:
        for c in range(col - 1, col + 2):
            for r in range(row - 1, row + 2):
                if schematic[r][c] == "*":
                    return (r, c)
    return None
def checkSurroundingCharsForSymbols(schematic, row, col):
    if row == 0:
        for c in range(col - 1, col + 2):
            for r in range(row, row + 2):
                if not schematic[r][c].isdigit() and schematic[r][c] != ".":
                    return True
    elif col == 0:
        for c in range(col, col + 2):
            for r in range(row - 1, row + 2):
                if not schematic[r][c].isdigit() and schematic[r][c] != ".":
                    return True
    elif row == len(schematic) - 1:
        for c in range(col - 1, col + 2):
            for r in range(row - 1, row):
                if not schematic[r][c].isdigit() and schematic[r][c] != ".":
                    return True
    elif col == len(schematic[0]) - 1:
        for c in range(col - 1, col):
            for r in range(row - 1, row + 2):
                if not schematic[r][c].isdigit() and schematic[r][c] != ".":
                    return True
    else:
        for c in range(col - 1, col + 2):
            for r in range(row - 1, row + 2):
                if not schematic[r][c].isdigit() and schematic[r][c] != ".":
                    return True
    return False

       
if __name__ == "__main__":
    doPartOne("day3.txt")
    doPartTwo("day3.txt")