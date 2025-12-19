
def main():
    total = 0
    for n in range(1,1001):
        total += n**n
    total_str = str(total)
    print(total_str[-10:])

main()

# Daha kullanışlı, üs almada bunu kullan !!!
# pow(x,y)      x**y
# pow(x,y,z)    x**y % z 

"""

def main():
    total = 0
    mod = 10**10  # Son 10 basamak için mod 10^10
    for n in range(1, 1001):
        total = (total + pow(n, n, mod)) % mod
    print(str(total).zfill(10))  # 10 basamak olarak yazdir

if __name__ == '__main__':
    main()
    
"""