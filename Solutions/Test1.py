
total = 0
for num in range(1,1001):
    
    if(num%3 == 0 and num%5 == 0):
        total += num
    elif(num%3 == 0):
        total += num
    elif(num%5 == 0):
        total += num
print("Total of numbers multiples of 3 or 5:", total)


        