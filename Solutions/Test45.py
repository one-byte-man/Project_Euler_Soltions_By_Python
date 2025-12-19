# T = n*(n+1)/2
# P = n*(3*n-1)/2
# H = n*(2*n-1) 

LIMIT = 100000

def main():
    triangle = {a*(a+1)//2 for a in range(1,LIMIT)}
    pentagonal = {a*(3*a-1)//2 for a in range(1,LIMIT)}
    hexagonal = {a*(2*a-1) for a in range(1,LIMIT)}
    
    for num in triangle:
        if num in pentagonal and num in hexagonal:
            print("T and P and H :",num)

    
    common = triangle & pentagonal & hexagonal
    print(common)

main()

# | (pipe)   Birleşim (Union)          İki kümedeki TÜM elemanlar (tekrarsız)         {1,2} | {2,3} = {1,2,3}
# & (and)    Kesişim (Intersection)    İki kümedeki ORTAK elemanlar                   {1,2} & {2,3} = {2}
# - (minus)  Fark (Difference)         İlk kümede olup diğerinde OLMAYANLAR          {1,2} - {2,3} = {1}
# ^ (xor)    Simetrik Fark (Symmetric) Sadece bir kümede olan elemanlar (özel veya)   {1,2} ^ {2,3} = {1,3}