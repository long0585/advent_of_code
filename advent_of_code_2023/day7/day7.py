import time

def doPartOne(filename):
    file = open(filename, "r")
    hand_value_map = {}
    hands = []
    for line in file.readlines():
        hand_value_pair = line.split(" ")
        hand_value_map[hand_value_pair[0]] = int(hand_value_pair[1])
        hands.append(hand_value_pair[0])
    sort(hands)
    total = 0
    for i in range(len(hands)):
        bid = hand_value_map.get(hands[i])
        total += bid * (i + 1)
    return total
def doPartTwo(filename):
    file = open(filename, "r")
    hand_value_map = {}
    hands = []
    for line in file.readlines():
        hand_value_pair = line.split(" ")
        hand_value_map[hand_value_pair[0]] = int(hand_value_pair[1])
        hands.append(hand_value_pair[0])
    sortPartTwo(hands)
    total = 0
    for i in range(len(hands)):
        bid = hand_value_map.get(hands[i])
        total += bid * (i + 1)
    return total
def sort(hands):
    for i in range(1, len(hands)):
        key = hands[i]
        j = i - 1
        while j >= 0 and compareCards(key, hands[j]) > 0:
            hands[j + 1] = hands[j]
            j = j - 1
        hands[j + 1] = key
def sortPartTwo(hands):
    for i in range(1, len(hands)):
        key = hands[i]
        j = i - 1
        while j >= 0 and compareCardsPartTwo(key, hands[j]) > 0:
            hands[j + 1] = hands[j]
            j = j - 1
        hands[j + 1] = key

def compareCards(left, right): # Returns 1 if right is greater, -1 if left is greater
    if getStrength(left) > getStrength(right):
        return -1
    elif getStrength(left) < getStrength(right):
        return 1
    else:
        for i in range(len(left)):
            if left[i].isdigit() and right[i].isdigit():
                if left[i] > right[i]:
                    return -1
                elif left[i] < right[i]:
                    return 1
            else:
                letter_ranks = {"1": -9, "2": -8, "3": -7, "4": -6, "5": -5, "6": -4, "7": -3, "8": -2, "9": -1, "T": 0, "J": 1, "Q": 2, "K": 3, "A": 4}
                if letter_ranks.get(left[i]) > letter_ranks.get(right[i]):
                    return -1
                elif letter_ranks.get(left[i]) < letter_ranks.get(right[i]):
                    return 1
def compareCardsPartTwo(left, right):
    if getStrengthPartTwo(left) > getStrengthPartTwo(right):
        return -1
    elif getStrengthPartTwo(left) < getStrengthPartTwo(right):
        return 1
    else:
        for i in range(len(left)):
            letter_ranks = {"J": -9, "2": -8, "3": -7, "4": -6, "5": -5, "6": -4, "7": -3, "8": -2, "9": -1, "T": 0, "Q": 2, "K": 3, "A": 4}
            if letter_ranks.get(left[i]) > letter_ranks.get(right[i]):
                return -1
            elif letter_ranks.get(left[i]) < letter_ranks.get(right[i]): 
                return 1
    
def getStrength(hand):
    if (hand[0] == hand[1] == hand[2] == hand[3] == hand[4]):
        return 6
    elif isFourOfAKind(hand):
        return 5
    elif isFullHouse(hand):
        return 4
    elif isThreeOfAKind(hand):
        return 3
    elif isTwoPair(hand):
        return 2
    elif isPair(hand):
        return 1
    else:
        return 0
def getStrengthPartTwo(hand):
    if "J" not in hand:
        return getStrength(hand)
    highest_rank = -1
    letter_ranks = {"2": -8, "3": -7, "4": -6, "5": -5, "6": -4, "7": -3, "8": -2, "9": -1, "T": 0, "Q": 2, "K": 3, "A": 4}
    for key in letter_ranks.keys():
        new_hand = hand.replace("J", key)
        rank_of_hand = getStrength(new_hand)
        if rank_of_hand > highest_rank:
            highest_rank = rank_of_hand
    return highest_rank


def isFourOfAKind(hand):
    for letter in hand:
        if hand.count(letter) == 4:
            return True
    return False
def isThreeOfAKind(hand): 
    for letter in hand:
        if hand.count(letter) == 3:
            return True
    return False
def isTwoPair(hand):
    numPairs = 0
    used_letters = ""
    for letter in hand:
        if hand.count(letter) == 2 and letter not in used_letters:
            numPairs += 1
            used_letters += letter
    if numPairs == 2:
        return True
    return False
def isPair(hand):
    for letter in hand:
        if hand.count(letter) == 2:
            return True
    return False
def isFullHouse(hand):
    return isThreeOfAKind(hand) and isPair(hand)
    
if __name__ == "__main__":
    start_time = time.time()
    print("Part One", doPartOne("day7.txt"))
    print("--- %s seconds ---" % (time.time() - start_time))
    print("Part Two", doPartTwo("day7.txt"))
    print("--- %s seconds ---" % (time.time() - start_time))
    