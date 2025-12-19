# Limit 1.000.000.000
# 1+2+...+9=45 ve 1+2+...+8 = 36, 3'e bölünür bu yüzden sınır 7654321 olmalı

def main():
    for n in range(7654321, 0, -2):
        if is_pandigital(str(n)) and is_prime(n):
            print("En büyük pandigital asal:", n)
            break

def is_pandigital(n):
    ln = len(n)
    array = "123456789"
    return set(n) == set(array[:ln])

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

main()