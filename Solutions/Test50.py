# 2+3+5+7+11+13=41  6 terms     < 100
# ... = 953         21 terms    < 1000
# < 1.000.000

def main():
    limit = 1000000
    answer,rs = find_longest_consecutive_prime_sum(limit)
    print(f"SUM: {answer}")
    print("The Squence..........\n",rs)

def sieve_of_eratosthenes(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            for j in range(i*i, limit+1, i):
                sieve[j] = False
    primes = [i for i, is_prime in enumerate(sieve) if is_prime]
    return primes, sieve

def find_longest_consecutive_prime_sum(limit):
    primes, is_prime = sieve_of_eratosthenes(limit)
    prime_set = set(primes)
    max_length = 0
    result_prime = 0
    rs = []
    
    for i in range(len(primes)):
        current_sum = 0
        #print("-------")
        for j in range(i, len(primes)):
            #print(f"i: {i} | j: {j}")
            current_sum += primes[j]
            if current_sum > limit:
                break
            if current_sum in prime_set and (j - i + 1) > max_length:
                max_length = j - i + 1
                result_prime = current_sum
                rs = primes[i:j+1]
    return result_prime,rs

"""     --Work--
        [i : j+1] 
        -->  |0 0|0 1|0 2|0 ...|0 len(primes)+1| 
        --> |1 1|1 2|1 ...|1 len(primes)+1| 
        --> |... len(primes]+1|
"""

main()