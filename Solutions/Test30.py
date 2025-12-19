# Problem 30

def Main():
    total = 0
    for i in range(2,354294):
        if DigitFifthPowers(i):
            print(">>> ",i)
            total += i
    print(f"Sum = {total}")

def DigitFifthPowers(num):
    numString = str(num)
    sumDigits = 0
    for d in numString: sumDigits += (int(d))**5
    if sumDigits == num: return True
    else: return False
    
Main()