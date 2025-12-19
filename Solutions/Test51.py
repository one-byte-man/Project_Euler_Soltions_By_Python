from itertools import combinations

def main():
    limit = 1000000
    print("Asallar hesaplanıyor...")
    primes = sieve_of_eratosthenes(limit)
    
    # KRİTİK HAMLE 1: Listeyi Set'e çeviriyoruz.
    # Bu, "if n in primes_set" sorgusunu O(N)'den O(1)'e düşürür.
    primes_set = set(primes) 
    
    print("Arama başlıyor...")
    
    # Ana döngü
    for prime in primes:
        prime_str = str(prime)
        uzunluk = len(prime_str)
        
        # Sadece tekrar eden rakamları kontrol edelim (Optimization)
        # Örneğin sayı 121313 ise, sadece '1'lerin olduğu pozisyonları veya '3'leri deneriz.
        # 0, 1, 2 rakamlarını kontrol etmek yeterli (8'li aile için)
        for digit in '012': 
            if prime_str.count(digit) >= 3: # En az 3 tane aynı rakam varsa (Euler kuralı genelde 3'lü değişim ister)
                
                # O rakamın bulunduğu indeksleri bul
                indices = [i for i, x in enumerate(prime_str) if x == digit]
                
                # Bu indekslerin kombinasyonlarına bak (genelde tamamını değiştirmek gerekir ama biz yine de bakalım)
                # Aslında Euler 51 için genelde tekrar edenlerin HEPSİ değiştirilir.
                # Ama senin genel mantığını koruyarak şöyle bir pattern oluşturalım:
                
                # Orijinal sayıdaki tekrar eden rakamın yerlerini alalım
                count, smallest = test_family(prime_str, indices, primes_set)
                
                if count >= 8:
                    print(f"BULUNDU! Aile büyüklüğü: {count}")
                    print(f"En küçük üye: {smallest}")
                    return # Exit main

def test_family(original_str, indices, primes_set):
    family_count = 0
    smallest = float('inf')
    
    # 0'dan 9'a tüm rakamları dene
    for d in '0123456789':
        # Leading zero (baştaki sıfır) kontrolü
        if d == '0' and 0 in indices:
            continue
            
        # Stringi listeye çevirip değişimi yap
        temp_list = list(original_str)
        for index in indices:
            temp_list[index] = d
        
        new_num_str = "".join(temp_list)
        new_num = int(new_num_str)
        
        # Hızlı kontrol (O(1))
        if new_num in primes_set:
            family_count += 1
            if new_num < smallest:
                smallest = new_num
                
    return family_count, smallest

def sieve_of_eratosthenes(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            for j in range(i*i, limit+1, i):
                sieve[j] = False
    return [i for i, is_prime in enumerate(sieve) if is_prime]

if __name__ == "__main__":
    main()