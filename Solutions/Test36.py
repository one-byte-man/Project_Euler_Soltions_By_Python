# Polindrome
# 585 - 1001001001 it's same from left and right
# bin(585) = "0b1001001001"
# NOT: Odd number

def Main():
    total = 0
    for i in range(1,1000000+1,2):
        if is_palindrome_decimal(i) and is_palindrome_binary(i):
            total += i
            print(f"{i} is polindrome.")
    print("Sum: ",total)

def is_palindrome_decimal(num):
    s = str(num)
    return s == s[::-1]

def is_palindrome_binary(num):
    s = bin(num)[2:]
    return s == s[::-1]

Main()