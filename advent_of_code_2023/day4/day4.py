def doPartOne(filename):
    file = open(filename, "r")
    file_lines = file.readlines()
    sum = 0
    for line in file_lines:
        line = line.split(": ")[1] # Remove the "Card: XX" from each line
        winningNumbers = line.split(" |")[0]
        winningNumbers = winningNumbers.split(" ")
        myNumbers = line.split("| ")[1]
        myNumbers = myNumbers.split(" ")
        # Clean up whitespace and newline symbols from lists
        for num in myNumbers:
            if num == "":
                myNumbers.remove("")
        for num in myNumbers:
            if "\n" in num:
                myNumbers.remove(num)
                num = num.replace("\n", "")
                myNumbers.append(num)
        for num in winningNumbers:
            if num == "":
                winningNumbers.remove("")
        sum += calculateEachScore(myNumbers, winningNumbers)
    return sum
        
def doPartTwo(filename):
    file = open(filename, "r")
    file_lines = file.readlines()
    sum = 0
    listWinningNums = []
    listMyNums = []
    for line in file_lines:
        line = line.split(": ")[1] # Remove the "Card: XX" from each line
        winningNumbers = line.split(" |")[0]
        winningNumbers = winningNumbers.split(" ")
        myNumbers = line.split("| ")[1]
        myNumbers = myNumbers.split(" ")
        # Clean up whitespace and newline symbols from lists
        for num in myNumbers:
            if num == "":
                myNumbers.remove("")
        for num in myNumbers:
            if "\n" in num:
                myNumbers.remove(num)
                num = num.replace("\n", "")
                myNumbers.append(num)
        for num in winningNumbers:
            if num == "":
                winningNumbers.remove("")
        listWinningNums.append(winningNumbers)
        listMyNums.append(myNumbers)
    for i in range(len(listMyNums)):
        numToAdd = calculateNumCopies(listMyNums, listWinningNums, i)
        sum += numToAdd
        # print("Card", i + 1, "results in", calculateNumMatches(listMyNums[i], listWinningNums[i]), "matches")
        # print("Card", i + 1, "results in", numToAdd, "cards")
    return sum
        
def calculateNumCopies(listMyNums, listWinningNums, idx):
    result = 1
    numCopies = 0
    for num in listMyNums[idx]:
        if num in listWinningNums[idx]:
            numCopies += 1
    if numCopies == 0:
        return 1
    for i in range(1, numCopies + 1):
        if (i + idx < len(listMyNums)):
            result += calculateNumCopies(listMyNums, listWinningNums, i + idx)
    return result

def calculateEachScore(myNumbers, winningNumbers):
    thisScore = 0
    for num in myNumbers:
        if num in winningNumbers:
            if thisScore == 0:
                thisScore = 1
            else:
                thisScore *= 2
    return thisScore

def calculateNumMatches(myNumbers, winningNumbers):
    thisScore = 0
    for num in myNumbers:
        if num in winningNumbers:
            thisScore += 1
    return thisScore
    
        


if __name__ == "__main__":
    print("Part one:", doPartOne("day4.txt"))
    print("Part two:", doPartTwo("day4.txt"))