import os

def changeWordsToNumbers(input, output):
    input_lines = input.readlines()
    numbers = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    editedNumbers = ["o1e", "t2o", "t3e", "f4r", "f5e", "s6x", "s7n", "e8t", "n9e"]
    for line in input_lines:
        newline = line
        for number in numbers:
            if number in newline:
                idx = numbers.index(number)
                newline = newline.replace(number, editedNumbers[idx])
        output.write(newline)
                


def getDigitsFromFile(filename):
    file = open(filename, "r")
    rfile = open("day1_2.txt", "r+")
    rfile.truncate(0)
    changeWordsToNumbers(file, rfile)
    file.seek(0)
    rfile.seek(0)
    lines = rfile.readlines()
    sum = 0
    letters = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    for line in lines:
        is_first_digit = -1
        is_last_digit = -1
        for char in line:
            if char.isdigit():
                if is_first_digit == -1 and is_last_digit == -1:
                    is_first_digit = char
                    is_last_digit = char
                elif is_last_digit != -1:
                    is_last_digit = char
        numToAdd = 10 * int(is_first_digit) + int(is_last_digit)
        print(numToAdd)
        sum += numToAdd
    print(sum)
    file.close()
    rfile.close()
                




if __name__ == "__main__":
    getDigitsFromFile("day1.txt")