# d1 + d10 + d100 + d1000 + d10000 + d100000 + d1000000
# max = 1.000.000

def main():
    d = 1
    result = 1
    while d < 1_000_001:
        decimal = create_decimal(1_000_001)
        print(decimal[d-1])
        result *= int(decimal[d-1])
        d *= 10
    print(result)

def create_decimal(limit):
    decimal = ""
    num = 1
    while len(decimal) < limit:
        decimal += str(num)
        num += 1
    return decimal

main()