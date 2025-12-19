biggest = 0
sayi = 0
for i in range(1_000_000,0,-1):
    k = i
    numerator = 1
    while k > 1:
        if k % 2 == 0:
            k = k//2
            numerator += 1
        else:
            k = 3*k+1
            numerator += 1
    if biggest < numerator:
        biggest = numerator
        sayi = i
print(f"Sayi: {sayi}  |  Toplam Adim Sayisi: {biggest}")



