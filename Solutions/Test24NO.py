#      !!!!!!!!!!
# Lexicographic Permutations PE 24 Not solved yet
#      !!!!!!!!!!
def Main():
    result = []
    print(nthPermutation(10,result))
    

def nthPermutation(number,result,iused = []):
    count = 0
    length = 4
    x = 0
    for i in range(0,length):
        count += Factorial(length-x-1)
        if count < number:
            x = 0
            continue
        if count > number:
            result.append(i)
            x+=1
    return result



def Permutation(arr,length):
    nums = [0,0,0,0,0,0,0,0,0,0]
    up = Factorial(length)
    down = 1

    for i in range(0,10):
        for j in arr:
            if i == j:
                nums[i]+=1
    
    for k in nums:
        down*=Factorial(k)

    return up/down

def Factorial(num):
    if num == 0: return 1
    return num*Factorial(num-1)

Main()