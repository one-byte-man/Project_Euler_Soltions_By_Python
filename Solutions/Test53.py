# Answer = 4075

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)

def factorial_list(max):
    facts = [1] * (max+1)
    for i in range(1, max+1):
        facts[i] = factorial(i)
    return facts

def combination(n,r,facts):
    return facts[n] // (facts[r] * facts[n-r])


def main():
    max = 100
    facts = factorial_list(max)
    counter = 0
    for n in range(1,max+1):
        for r in range(1,max+1):
            comb = combination(n,r,facts)
            if(comb > 1_000_000):
                counter += 1
                # print(f"C({n} , {r}) = {comb}")
    print("number of values that are greater than one-million: ",counter)

main()