# what is the 10.000th prime number

def Main():
    nthprm = int(input("Which prime number: "))
    print(f"{nthprm}. prime number is = {nthPrime(nthprm)}")

def nthPrime(nthNum):
    counter = 0
    number = 1
    while True:
        number += 1
        if isPrime(number):
            counter += 1
        if counter == nthNum:
            break
    return number

def isPrime(num):
    if num < 2: return False
    for i in range(2,(num//2)+1):
        if num % i == 0: return False
    return True

Main()