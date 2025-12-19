# start and end with 3,7

def main():
    primes_set = sieve_of_eratosthenes(1000000)
    total = 0
    for n in range(11,1000001,2):
        if n not in primes_set:
            continue
        if str(n)[-1] not in ["3","7"]:
            continue
        if is_truncatable(n,primes_set):
            print(n)
            total += n
    print("Sum: ",total)

def is_truncatable(p,primes_set):
    s = str(p)
    # Soldan kes: 3797 -> 797 -> 97 -> 7
    for i in range(1, len(s)):
        if int(s[i:]) not in primes_set:
            return False
    # Sağdan kes: 3797 -> 379 -> 37 -> 3
    for i in range(1, len(s)):
        if int(s[:-i]) not in primes_set:
            return False
    return True

def sieve_of_eratosthenes(n):
    is_prime = [True] * (n+1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n+1, i): # Bulunan asal sayının katlarını eler
                is_prime[j] = False
    primes = set()
    for i in range(2, n+1):
        if is_prime[i]:
            primes.add(i)
    return primes

main()