# d < 1000

def Main():
    longest = 0 
    num = 0
    for i in range(1,1000):
        output = tekrarEdenKesim(i)
        if output > longest:
            longest = output
            num = i
    print(f"En uzun dongu: {longest}, d = {num}\n")


def tekrarEdenKesim(num):
    kesim = [-1]*1000

    value = 1
    position = 0
    while (kesim[value] == -1 and value != 0):
        kesim[value] = position
        value = (value*10) % num
        position += 1

    if value == 0: return 0

    return position - kesim[value]

Main()