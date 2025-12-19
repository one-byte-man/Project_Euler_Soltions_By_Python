en_buyuk = 0

for sayi1 in range(1000,100,-1):
    for sayi2 in range (1000,100,-1):
        sonuc = sayi1 * sayi2
        str_sonuc = str(sonuc)
        
        if str_sonuc == str_sonuc[::-1]:
            if sonuc > en_buyuk:
                en_buyuk = sonuc
                sayi_1 = sayi1
                sayi_2 = sayi2
print("{0} x {1} = {2}".format(sayi_1,sayi_2,en_buyuk))

        

