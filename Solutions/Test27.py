
def Main():
    result = CreateFormula()
    op = ""
    print(f" a x b = {result[1] * result[2]}")
    if result[1] < 0:
        result[1] *= -1
        op = "-"
    print(f"En uzun ardisik asal dizisini üreten 2.dereceden formul n*n {op} {result[1]}n + {result[2]}")
    print(f"Bu formulun en uzun ardisik asal sayi dizisinin uzunlugu: {result[0]}")
    
def CreateFormula():
    result = [0,0,0]
    for a in range(-999,1000):
        for b in PrimeNumbers():
            numofPrimes = PrimeCounter(a,b)
            if numofPrimes > result[0]:
                result[0] = numofPrimes
                result[1] = a
                result[2] = b
    return result

def PrimeCounter(a,b):
    counter = 0
    n = 0
    while True:
        if isPrime(Equal(n,a,b)):
            counter += 1
            n += 1
        else: break
    return counter

def Equal(n,a,b):
    return n*n + a*n + b

def PrimeNumbers():
    primes = []
    for i in range(2,1001):
        if isPrime(i): primes.append(i)
    return primes

def isPrime(num):
    if num < 2: return False
    for i in range(2,int(num/2)+1): 
        if num % i == 0: return False
    return True

Main()