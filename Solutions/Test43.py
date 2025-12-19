# d4 = 0,2,4,6,8
# d3 + d4 + d5 = 3k
# d7 = (d6+d8)%11
# d1 != d2 != d3 != ... != d10
# d1 != 0
# d6 = 5
# 1406357289

def main():
    pandigital_numbers = []
    by11 = by_11()
    #print(by11)
    for d678 in by11:
        if is_used_one(d678):
            main_loop(str(d678),pandigital_numbers)
    print(pandigital_numbers)
    print("SUM = ",sum(pandigital_numbers))

def list_to_Number(lst):
    #print("LIST:",lst)
    num = ""
    for n in lst:
        num += str(n)
    return int(num)

def main_loop(d678_str,pandigitals):
    number = [-1]*10
    is_used = [False]*10
    for i,d in enumerate(d678_str,0):
        is_used[int(d)] = True
        number[5+i] = int(d678_str[i])
    for i in range(0,10):
        if not is_used[i]:
            if int(str(number[6])+str(number[7])+str(i))%13 == 0:
                is_used[i] = True
                number[8] = i
                for j in range(0,10):
                    if not is_used[j]:
                        if int(str(number[7])+str(number[8])+str(j))%17 == 0:
                            is_used[j] = True
                            number[9] = j
                            for k in range(0,10):
                                if not is_used[k]:
                                    if int(str(k)+str(number[5])+str(number[6]))%7 == 0:
                                        is_used[k] = True
                                        number[4] = k
                                        for l in range(0,10,2):
                                            if not is_used[l]:
                                                is_used[l] = True
                                                number[3] = l
                                                for m in range(0,10):
                                                    if not is_used[m]:
                                                        if (m+number[3]+number[4])%3 == 0:
                                                            is_used[m] = True
                                                            number[2] = m
                                                            for a in range(1,10):
                                                                for b in range(0,10):
                                                                    if not is_used[a] and not is_used[b] and a != b:
                                                                        is_used[a] = True
                                                                        is_used[b] = True
                                                                        number[0] = a
                                                                        number[1] = b
                                                                        #print(number,"-----",is_used)
                                                                        pandigitals.append(list_to_Number(number))
                                                                        is_used[a] = False
                                                                        is_used[b] = False
                                                            is_used[m] = False
                                                is_used[l] = False
                                        is_used[k] = False
                            is_used[j] = False
                is_used[i] = False



def is_used_one(num):
    is_used = [0]*10
    for n in str(num):
        is_used[int(n)]=1
    if sum(is_used) == 3: return True
    return False

def by_11():
    return {i*11 for i in range(0,100) if i*11 < 600 and i*11 > 500}

main()