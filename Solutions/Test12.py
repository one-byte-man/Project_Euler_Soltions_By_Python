import math

def FindDivisors(number):
    divisors = []
    for i in range(1, int(math.sqrt(number)) + 1):
        if number % i == 0:
            divisors.append(i)
            if i != number // i:  # Eğer bölen çift değilse
                divisors.append(number // i)
    print(divisors)
    return len(divisors)

def TriangleNumbers():
    number = 1
    while True:
        total = number * (number + 1) // 2  # Üçgen sayıyı hesapla
        if FindDivisors(total) > 500:  # Eğer 500'den fazla böleni varsa
            return total  # Üçgen sayıyı döndür
        number += 1  # Sonraki n'ye geç

def Main():
    print("The Number is : ", TriangleNumbers())

# Ana fonksiyonu çalıştır
Main()

