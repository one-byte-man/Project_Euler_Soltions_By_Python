def Main():
    values = [1,1,1,1]
    total = 1
    i = 1
    a = 1001
    border = a*a

    while values[3] != border:
        values[(i-1)%4] += i*2
        total += values[(i-1)%4]
        i += 1

    print("Sum: ",total)

Main()