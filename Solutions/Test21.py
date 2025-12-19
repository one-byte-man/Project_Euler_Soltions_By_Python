def Main():
    numbers = []
    for num in range(1,10000):
        dvd1 = Divisor(num)
        dvd2 = Divisor(dvd1)
        if (num != dvd1) and (num == dvd2):
            print(f"num:{num} dvd1:{dvd1} dvd2:{dvd2}")
            numbers.append(num)
            numbers.append(dvd1)
    total = sum(numbers)
    print(total)

def Divisor(num):
    dvd = []
    for x in range(1, num // 2 + 1):  # 1'den num // 2'ye kadar dolaş
        if num % x == 0:  # Eğer tam bölünüyorsa
            dvd.append(x)
    return sum(dvd)  # Bölenlerin toplamını döndür

Main()
