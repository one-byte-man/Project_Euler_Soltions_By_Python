#1. 1000 <= a < b < c <= 9999 
#2. a,b,c is prime
#3. c-b = b-a
#4. a,b,c is permutation of each others
#Answer = a_b_c 12 digit

def main():
    primes = primes_number()
    result_list = []
    nums = []
    diff = 0
    for n in range(1,len(primes)-1):
        for i in range(0,n):
            diff = primes[n] - primes[i]
            c = primes[n] + diff
            if c in primes:
                nums = [primes[i],primes[n],c]
                if is_permutation_of_each_others(nums):
                    result_list.append(nums)
                    print(f"{nums[0]}\n{nums[1]}\n{nums[2]}")
                    print("-----")
    for lst in result_list:
        print(f"{lst[0]}{lst[1]}{lst[2]}")
        print("-------------")


def is_permutation_of_each_others(nums = [0,1,2]):
    str_0,str_1,str_2 = str(nums[0]),str(nums[1]),str(nums[2])
    return digits(str_0) == digits(str_1) and digits(str_0) == digits(str_2)

"""return sorted(str_0) == sorted(str_1) == sorted(str_2)"""

def digits(num_str):
    return {int(n) for n in num_str}

def primes_number():
    return [n for n in range(1000,10000) if is_prime(n)]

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