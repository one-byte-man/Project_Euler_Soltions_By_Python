# 1 < a < 20 n % a == 0  smallest n

def Main():
    n = 20 # Means 1 to n
    mainList = FullyList(n)
    rs = 1
    for i in range(0,n+1):
        rs *= i**mainList[i]
    print("Result = ",rs)

def FullyList(n):
    mainList = [0]*(n+1)
    for i in range(n,1,-1):
        divisors = FindDivisors(i)
        if sum(divisors) == 0:
            if mainList[i] == 0: mainList[i] = 1
        else: Increaser(mainList,divisors)
    print(f"*********\n{mainList}\n*********")
    return mainList

def Increaser(mainList,divisors):
    for i in range(2,len(divisors)):
        if mainList[i] < divisors[i]:
            mainList[i] = divisors[i]

def FindDivisors(num):
    print("num: ",num)
    divisors =[0]*(num//2 + 1)
    i = 2
    while i < len(divisors):
        if num % i == 0:
            num = num / i
            divisors[i] += 1
        else: i += 1
    print("dvd: ",divisors)
    print("--------------")
    return divisors

Main()