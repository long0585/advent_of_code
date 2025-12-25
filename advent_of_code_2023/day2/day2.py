def doPartOne(filename):
    file = open(filename, "r")
    lines = file.readlines()
    sum = 0
    for line in lines:
        game_id = line.split(" ")[1]
        game_id = game_id.replace(":", "")
        colors = line.split()
        colors.remove(colors[0])
        colors.remove(colors[0]) # Removes "Game: [num]" from colors list
        isValidGame = True
        prevNum = -1
        for item in colors:
            isInt = True
            try:
                int(item)
            except ValueError:
                isInt = False
            if (isInt):
                prevNum = int(item)
            else:
                if "red" in item:
                    if prevNum > 12:
                        isValidGame = False
                if "green" in item:
                    if prevNum > 13:
                        isValidGame = False
                if "blue" in item:
                    if prevNum > 14:
                        isValidGame = False
        if (isValidGame):
            sum += int(game_id)
    print("Part one:", sum)
def doPartTwo(filename):
    file = open(filename, "r")
    lines = file.readlines()
    sum = 0
    for line in lines:
        game_id = line.split(" ")[1]
        game_id = game_id.replace(":", "")
        colors = line.split()
        colors.remove(colors[0])
        colors.remove(colors[0]) # Removes "Game: [num]" from colors list
        prevNum = -1
        red = -1
        blue = -1
        green = -1
        for item in colors:
            isInt = True
            try:
                int(item)
            except ValueError:
                isInt = False
            if isInt:
                prevNum = int(item)
            else:
                if "red" in item:
                    if prevNum > red:
                        red = prevNum
                if "blue" in item:
                    if prevNum > blue:
                        blue = prevNum
                if "green" in item:
                    if prevNum > green:
                        green = prevNum
        sum += red*green*blue
    print("Part Two:", sum)




    

if __name__ == "__main__":
    doPartOne("day2.txt")
    doPartTwo("day2.txt")