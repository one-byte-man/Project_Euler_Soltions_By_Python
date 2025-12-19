sayi1 = 1
sayi2 = 0
total = 0
while sayi2 < 4000000:
    sayi2 += sayi1
    sayi1 += sayi2
    if sayi2 % 2 == 0:
        total += sayi2
    if sayi1 % 2 == 0:
        total += sayi1
print(total)