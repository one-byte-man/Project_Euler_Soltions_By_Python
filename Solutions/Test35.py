# 197  -   197, 971, 719 Circular Primes
# 1 - 1.000.000 How many ?
# Soru Tamamlandı ama Optimizasyon istiyor
# num 0,2,3,4,5,6,8 içermemeli
# Eğer num CP ise diğer tüm rotasyonları da CP olur

def Main():
    primes_set = sieve_of_eratosthenes(1000000)
    circular_primes = set()
    visited = set()
    
    for num in range(2, 1000000):
        if num not in primes_set:
            continue
        if num in visited:
            continue
        if not is_candidate(num):  # Senin eklediğin kural!
            continue
            
        rotations = get_rotations(num)
        if all(rot in primes_set for rot in rotations):
            circular_primes.update(rotations)
        visited.update(rotations)  # Hepsi ziyaret edildi
        
    print("Number of Circular Primes below 1 million:", len(circular_primes))

def get_rotations(n):
    s = str(n)
    return {int(s[i:] + s[:i]) for i in range(len(s))}

"""
rotations_set = set()
for i in range(len(s)):
    new_str = s[i:] + s[:i]
    new_num = int(new_str)
    rotations_set.add(new_num)
return rotations_set
"""

def is_candidate(n):
    if n == 2 or n == 5:
        return True
    s = str(n)
    forbidden = {'0', '2', '4', '5', '6', '8'}
    return not any(char in forbidden for char in s)

"""
def my_any(iterable):
    for char in s:
        if char in forbidden:
            return False
    return True
"""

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

Main()