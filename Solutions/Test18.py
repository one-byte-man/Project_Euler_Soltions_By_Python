lines = [i.rstrip().split(" ") for i in open("Project_Euler_Soltions_By_Python\Solutions\Texts_Files\\numbersof18.txt",'r')]
#lines.sort(key=len,reverse=True)
def Sector(line):
    global lines
    new_line = []
    a = len(line)-2
    for i in range(len(line)-1):
        num = int(lines[a][i]) + max(int(line[i]),int(line[i+1]))
        new_line.append(num)
    if len(new_line) > 1:
        Sector(new_line)
    else: print(new_line[0])
Sector(lines[-1])