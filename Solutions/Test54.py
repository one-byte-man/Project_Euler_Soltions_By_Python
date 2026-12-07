# My System Logic (tours) 3D list
# [1.[[..1st hand...],[..2nd hand...]] , 2.[[..1st hand...],[..2nd hand...]] ... 1000.[[..1st hand...],[..2nd hand...]]]

# In the card game poker, a hand consists of five cards and are ranked, from lowest to highest, in the following way:
# High Card: Highest value card.
# One Pair: Two cards of the same value.
# Two Pairs: Two different pairs.
# Three of a Kind: Three cards of the same value.
# Straight: All cards are consecutive values.
# Flush: All cards of the same suit.
# Full House: Three of a kind and a pair.
# Four of a Kind: Four cards of the same value.
# Straight Flush: All cards are consecutive values of same suit.
# Royal Flush: Ten, Jack, Queen, King, Ace, in same suit.

# The cards are  2,3,...,9 T J Q K A
# The suits are C - clubs, D - dimaonds, H - hearts, S - spades

from enum import IntEnum

class PokerHand(IntEnum):
  HIGH_CARD = 1
  ONE_PAIR = 2
  TWO_PAIRS = 3
  THREE_OF_A_KIND = 4
  STRAIGHT = 5
  FLUSH = 6
  FULL_HOUSE = 7
  FOUR_OF_A_KIND = 8
  STRAIGHT_FLUSH = 9
  ROYAL_FLUSH = 10

def ReadFile(path):
    tours = []
    with open(path) as file:
        for tour in file:
            tour = tour.strip('\n').split(' ')
            hand1 = tour[:5]
            hand2 = tour[5:]
            tour = [hand1,hand2]
            tours.append(tour)
    return tours

def GetCardValues(card):    #return card value and suit [value, card[1]]
    N = card[0]
    values = {'T':10,'J':11,'Q':12,'K':13,'A':14}
    value = 0
    try:
        N = int(N)
        value = N
    except ValueError:
        value = values[N]

    return [value, card[1]]

def GetHandValues(hand):    #return handcards value as list
    cards = []
    for card in hand:
        cards.append(GetCardValues(card))
    cards.sort()
    return cards

def GetFrequency(values):
    counter = [0]*15
    used = []
    for val in values:
        v = val[0]
        counter[v] += 1
        if v not in used:
            used.append(v)
    card_frequncies = []
    freq = []
    for a in used:
        c= counter[a]
        freq.append(c)
        card_frequncies.append([c,a])
    freq.sort(reverse=True)
    card_frequncies.sort(reverse=True)
    return freq,card_frequncies

def IsStraight(values): # prolblem of ACE
    is_straight = True
    for i in range(4):
        if values[i][0] + 1 == values[i+1][0]:
            continue
        else:
            is_straight = False
            break
    if is_straight == True:
        return is_straight

    if values[4][0] == 14:
        for i in range(3):
                if values[i][0] + 1 == values[i+1][0]:
                    is_straight = True
                else:
                    is_straight = False
                    break
    return is_straight
    
def IsFlush(values):
    S = values[0][1]
    for i in range(1,5):
        if values[i][1] == S:
            continue
        else:
            return False
    return True

def RankIdentifier(hand):
    values = GetHandValues(hand)
    is_flush = IsFlush(values)
    is_straight = IsStraight(values)
    freq,card_frequncies = GetFrequency(values)

    if freq == [1,1,1,1,1]:
        if is_flush == True and is_straight == True:    # is Royal or Straight Flush
            if values[4][0] == 14 and values[3][0] == 13: 
                # very important detail values[3][0] == 13 because of A 2 3 4 5, will be 2 3 4 5 A
                result = PokerHand.ROYAL_FLUSH
            else:
                result = PokerHand.STRAIGHT_FLUSH
        elif is_flush == True and is_straight == False: # Flush
            result = PokerHand.FLUSH
        elif is_flush == False and is_straight == True: # Straight
            result = PokerHand.STRAIGHT
        else:  # High Card
            result = PokerHand.HIGH_CARD
    elif freq == [4,1]:
        result = PokerHand.FOUR_OF_A_KIND
    elif freq == [3,2]:
        result = PokerHand.FULL_HOUSE
    elif freq == [3,1,1]:
        result = PokerHand.THREE_OF_A_KIND
    elif freq == [2,2,1]:
        result = PokerHand.TWO_PAIRS
    elif freq == [2,1,1,1]:
        result = PokerHand.ONE_PAIR
    else:
        raise ValueError("Invalid poker hand frequency.")
    return result,card_frequncies

def CompareHand(tour): # p1 - p2
    hand1,hand2 = tour[0],tour[1]
    result1,cards1 = RankIdentifier(hand1)
    result2,cards2 = RankIdentifier(hand2)
    # print(">>>",hand1,hand2)
    # print("1>>",cards1)
    # print("2>>",cards2)
    if result1 > result2:
        # print("p1 WIN!", PokerHand(result1).name)
        return "p1"
    elif result1 < result2:
        # print("p2 WIN!", PokerHand(result2).name)
        return "p2"
    else:
        if result1 in (PokerHand.STRAIGHT, PokerHand.STRAIGHT_FLUSH): # For A 2 3 4 5 special case
            high1 = 5 if cards1[0][1] == 14 and cards1[-1][1] == 2 else cards1[0][1]
            high2 = 5 if cards2[0][1] == 14 and cards2[-1][1] == 2 else cards2[0][1]

            if high1 > high2:
                return "p1"
            elif high1 < high2:
                return "p2"

        if cards1 > cards2:
            return "p1"
        elif cards1 < cards2:
            return "p2"
        else:
            raise ValueError("Two poker hands have the same ranking. Tie Error!")

def WinCounterForPlayers(tours):
    p1_wins = 0
    p2_wins = 0
    for tour in tours:
        result = CompareHand(tour)
        if result == "p1":
            p1_wins += 1
        elif result == "p2":
            p2_wins += 1
        else:
            raise ValueError(f"Unexpected comparison result: {result}")
    print("Total number of provinces won by Player 1\n=> ",p1_wins)
    print("Total number of provinces won by Player 2\n=> ",p2_wins)

def main():
    path = "Project_Euler_Soltions_By_Python\\Solutions\\Texts_Files\\poker.txt"
    tours = ReadFile(path)
    WinCounterForPlayers(tours)

main()

# answer 
# Total number of provinces won by Player 1
# =>  376
# Total number of provinces won by Player 2
# =>  624