#  1 x 4 = 4   1+4+4 = 9
#  2 x 3 = 4   2+3+4 = 9
# 1,2,3,4,5,6,7,8,9

def Main():
    nums = []
    #Parsing(39,186,39*186,nums)
    One_Four(nums)
    Two_Three(nums)
    Display(nums)

def One_Four(array):
    for a in range(1,10):
        for b in range(1234,9877):
            Parsing(a,b,a*b,array)
            

def Two_Three(array):
    for a in range(12,99):
        for b in range(123,988):
            Parsing(a,b,a*b,array)

def Parsing(a,b,c,array):
    x = str(a)
    y = str(b)
    z = str(c)
    num = x + y + z
    if Counter(num):
        numStr = [int(x),int(y),int(z)]
        array.append(numStr)

def Counter(num):
    if len(num) != 9 and num.count("0") != 0: return False
    for i in range(1,10):
        if num.count(str(i)) != 1:
            return False
    return True

def Display(array):
    products = []
    for index in array:
        print(index[0]," x ",index[1]," = ",index[2])
        products.append(index[2])
    print("Array :",set(products))
    print("Sum = ",sum(set(products)))

Main()