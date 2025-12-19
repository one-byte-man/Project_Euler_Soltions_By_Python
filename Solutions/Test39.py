# p <= 1000
# p = a + b + c
# c^2 = a^2 + b^2

def main():
    sol_nums = 0
    result_p = 3
    result_sols = []
    for p in range(12,1001,2):
        sols = Toplam(p)
        ln = len(sols)
        if ln > sol_nums:
            sol_nums = ln
            result_p = p
            result_sols = sols
    print(f"Result p: {result_p}")
    print(f"Number of max solutions: {sol_nums}")
    print(f"Solutions: {result_sols}")
    

def Toplam(p):
    a,b,c = p-2,1,1
    sols = []
    for a in range(1,p//3 + 1):
        for b in range(a,(p-a)//2 + 1):
            c = p - (a+b)
            # print(f"a:{a} | b:{b} | c:{c}")
            if (a**2 + b**2) == c**2: sols.append([a,b,c])
    return sols

main()