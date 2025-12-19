def Total(number):
    total = 0
    for i in number:
        total += int(i)
    return total

num = int(input("NUMBER: "))
power = int(input("POWER: "))

print(f"Total of digits: {Total(str(num**power))}")


