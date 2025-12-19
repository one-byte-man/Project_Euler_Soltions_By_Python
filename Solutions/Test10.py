total = 0
number = 1
a = 0
while number <= 5_000:
    a += 1
    number += 1
    sayac = 0
    for i in range(1,a+2):
        if number % i == 0:
            sayac += 1
    if sayac == 2:
        total += number
print (f"Total: {total}")