def Fact(number):
    factorial = 1
    for i in range(1,number+1):
        factorial *= i
    return factorial

def WaysFounder(x,y):
    return int(Fact(x+y) / (Fact(x)*Fact(y)))

num1 = int(input("Enter width: "))
num2 = int(input("Enter Height: "))

print(f"There are \'{WaysFounder(num1,num2)}\' ways to reach right-down corner from left-down corner")


