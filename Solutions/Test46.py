# n = prime + 2 * (x**2)
# x**2 = (n-prime)/2

LIMIT = 10000

def main():
    primes_set = prime_numbers(LIMIT)
    # print(primes_set)
    n = 3
    while n<LIMIT:
        ctrl = True
        for x in range(0,LIMIT):
            if n in primes_set:
                ctrl = False
                break
            if 2*(x**2) < n:
                pr = n - 2*(x**2)
                if pr in primes_set:
                    #print(f"{n} = {pr} + 2 * ({x}**2)")
                    ctrl = False
            else: break
        if ctrl:
            print("Yazilamayan:",n)
            break
        n += 2


def prime_numbers(limit):
    return set(i for i in range(3,limit) if is_prime(i))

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