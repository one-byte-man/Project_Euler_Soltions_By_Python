# 192 and (1,2,3) == 192384576
# 10000 x 1 = 10000, 10000 x 2 = 20000 len(100002000) = 10 > 9
# Sınır = 10000

def main():
    pandigitals = Numerator()
    print("The highest pandigital is: ",max(pandigitals))

def Numerator():
    pandigitals = []
    for i in range(1,10001):
        s = ""
        j = 1
        while len(s) < 9:
            s += str(i*j)
            j += 1
        if is_pandigital(s):
            #print("Pandigital: ",i,"---",s)
            pandigitals.append(int(s))
    return pandigitals
        


def is_pandigital(s):
    return len(s) == 9 and set(s) == set("123456789")

main()