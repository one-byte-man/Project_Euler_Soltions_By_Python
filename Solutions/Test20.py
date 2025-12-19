def Fac(num):
    if num == 0: return 1
    return num*Fac(num-1)

def Sum(num):
    num = str(num)
    total = 0
    for char in num:
        total += int(char)
    return total

def Main():
    while True:
        try:
            num = int(input("Number: "))
            if num < 0:
                print("Enter a pozitive number")
                continue
            else:
                print("Factorial: ",Fac(num))
                print("Sum of the digits: ",Sum(Fac(num)))
                break
        except:
            print("Enter a number")
            continue
Main()