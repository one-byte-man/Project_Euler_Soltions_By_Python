def main():
    LIMIT = 10_000
    pents = pentagonal_numbers(LIMIT)
    pent_set = set(pents)  # ÖNCE BİR KERE SET OLUŞTUR!
    min_d = float('inf')
    ctrl = True
    for i in range(LIMIT):
        for j in range(i+1, LIMIT):
            plus = pents[i] + pents[j]
            diff = pents[j] - pents[i]  # j > i olduğu için fark pozitif
            if plus in pent_set and diff in pent_set:
                if diff < min_d:
                    min_d = diff
                    print(f"Minimal fark: {min_d}")
                    ctrl = False
                    break
        if not ctrl: break

def pentagonal_numbers(n):
    return [k*(3*k-1)//2 for k in range(1, n+1)]


if __name__ == '__main__':
    main()