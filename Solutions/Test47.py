# Find the first four consecutive integers to have four distinct prime factors each.
# 1000-9999

def main():
    limit = 1000000  # Arama sınırı
    # Her sayının kaç farklı asal çarpanı olduğunu tutan dizi
    factors = calculate_prime_factors_count(limit)
    # Ardışık 4 sayıyı bul
    result = find_four_consecutive(factors)
    print("First four consecutive integers :", result)

# Her asal sayı, katlarına "ben senin çarpanınım" diye işaret koyuyor.
def calculate_prime_factors_count(limit):
    factors = [0] * (limit + 1)  # Tüm değerleri 0 ile başlat
    for i in range(2, limit + 1):
        if factors[i] == 0:  # i asal ise
            for j in range(i, limit + 1, i):
                factors[j] += 1  # j'nin asal çarpan sayısını artır
    return factors

def find_four_consecutive(factors):
    count = 0
    for n in range(2, len(factors)):
        if factors[n] == 4:
            count += 1
            if count == 4:
                # 4 ardışık sayı bulundu, başlangıç noktasını hesapla
                start_index = n - 3
                return list(range(start_index, start_index + 4))
        else:
            count = 0  # Ardışıklık bozuldu, sıfırla
    return None  # Bulunamazsa (olması gerekmez)

if __name__ == '__main__':
    main()