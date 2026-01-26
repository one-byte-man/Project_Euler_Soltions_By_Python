# tn = n.(n+1)/2 triangle nums
# word  "SKY" -> 19 + 11 + 25 = 55 so SKY is triangle words
# Find number od triangle words in words.txt

def main():
    infile = read_file("Project_Euler_Soltions_By_Python\Solutions\Texts_Files\words.txt")
    how_many = 0
    for word in infile: 
        if is_triangle(abc_position(word[1:-1].upper())):
            how_many += 1
    print("Number of triangle words: ",how_many)

def is_triangle(num):
    max_value = 26*30
    triangle_nums = {n*(n+1)//2 for n in range(1,max_value) if n*(n+1)//2 <= max_value}
    return num in triangle_nums

def abc_position(word):
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    alphabeth = {j:i for i,j in enumerate(letters,1)}
    total = 0
    for letter in word: total += alphabeth[letter]
    return total

def read_file(text):
    with open(text) as file:
        infile = file.read()
        infile = infile.split(",")
        infile.sort()
    return infile

main()