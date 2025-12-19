
rs = 0
total = 0 
result = 0

for i in range(1,101):
    rs += (i*i)
    total += i
    
if (total*total) >= rs: result = (total*total)- rs
else: result = rs-(total*total)

print("Result: ",result)





