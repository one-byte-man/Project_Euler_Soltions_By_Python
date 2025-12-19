num = 600851475143
x = 2
liste = []
while x<=num:
    if num%x ==0:
        if liste.count(x) < 1:
            liste.append(x)
        num = num/x
    else:
        x += 1
print(liste)
