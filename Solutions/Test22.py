def Main():
    names = ReadFile()
    result = Multiply(names)
    print(result)

def ReadFile():
    with open("Project_Euler_Soltions_By_Python\Solutions\Texts_Files\\names.txt") as file:
        infile = file.read()
        infile = infile.split(",")
        infile.sort()
        # print(infile)
    return infile

def SumLetter(name):
    letters = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
    total = 0
    for num,letter in enumerate(letters,1):
        for i in name:
            if letter == i:
                total += num
    return total

def Multiply(names):
    result = 0
    for i in range(len(names)):
        result += (SumLetter(names[i][1:-1]) * (1+i))
    return result

Main()