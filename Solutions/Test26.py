# d < 1000

def Main():
    longest = 0 
    num = 0
    for i in range(1,1000):
        output = RepeatingSection(i)
        if output > longest:
            longest = output
            num = i
    print(f"The longest cycle: {longest}, d = {num}\n")


def RepeatingSection(num):
    section = [-1]*1000

    value = 1
    position = 0
    while (section[value] == -1 and value != 0):
        section[value] = position
        value = (value*10) % num
        position += 1

    if value == 0: return 0

    return position - section[value]

Main()