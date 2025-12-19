MAX = 2000
def Main():
    f1 = [0] * MAX 
    f2 = [0] * MAX
    f3 = [0] * MAX
    #print(f"{f1}\n----\n{f2}\n----\n{f3}")

    f1[MAX-1] = '1'
    f2[MAX-1] = '1'

    index = 2
    while True:
        topla(f1,f2,f3)
        #print(f"{f1}\n----\n{f2}\n----\n{f3}")

        if basamakSayisi(f3) >= 1000:
            print(f"1000 basamakli ilk fibonacci sayi {index+1}. siradadir.")
            break
    
        kopyala(f1,f2)
        kopyala(f2,f3)

        index +=1

def basamakSayisi(f):
    for i in range(0,MAX):
        if f[i] != '0':
            return MAX-i
    return 0

def topla(f1,f2,f3):
    elde = 0
    for i in range(MAX-1,-1,-1):
        toplam = int(f1[i]) + int(f2[i]) + elde
        elde = toplam//10
        f3[i] = str(toplam % 10)

def kopyala(f1,f2):
    for i in range(0,MAX):
        f1[i] = f2[i]
Main()