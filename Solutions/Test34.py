# 1! + 4! + 5! = 145

def Main():
    Counter()

def Counter():
    print("Numbers:")
    result = 0
    for i in range(3,2540160):
        total = DigitFactorial(str(i))
        if total == i:
            result += i
            print(i)
    print("Sum: ",result)


def DigitFactorial(numStr):
    total = 0
    for d in numStr: total += Fac(int(d))
    return total

def Fac(num):
    if num < 1: return 1
    return num*Fac(num-1)

Main()