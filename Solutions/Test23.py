# project euler 23

def Main():
    abundants = Abundants()
    abundants_set = set(abundants)  # hızlı lookup için
    print("sum of all the positive integers which cannot be written as the sum of two abundant numbers is equal to:")
    print("=", NumbersNotSumofTwoAbundants(abundants, abundants_set))

def isAbundant(num):
    total = 0
    for i in range(1, int(num / 2 + 1)):
        if num % i == 0:
            total += i
    return total > num

def Abundants():
    abundants = []
    for i in range(12, 28124):
        if isAbundant(i):
            abundants.append(i)
    return abundants

def isSumofTwoAbundants(num, abundants, abundants_set):
    for a in abundants:
        if a > num:
            break
        if (num - a) in abundants_set:
            return True
    return False

def NumbersNotSumofTwoAbundants(abundants, abundants_set):
    total = 0
    for i in range(1, 28124):
        if not isSumofTwoAbundants(i, abundants, abundants_set):
            print(i, "is not sum of two abundants")
            total += i
    return total

Main()
