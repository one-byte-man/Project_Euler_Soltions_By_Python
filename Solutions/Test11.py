all_number ="""08 02 22 97 38 15 00 40 00 75 04 05 07 78 52 12 50 77 91 08
49 49 99 40 17 81 18 57 60 87 17 40 98 43 69 48 04 56 62 00
81 49 31 73 55 79 14 29 93 71 40 67 53 88 30 03 49 13 36 65
52 70 95 23 04 60 11 42 69 24 68 56 01 32 56 71 37 02 36 91
22 31 16 71 51 67 63 89 41 92 36 54 22 40 40 28 66 33 13 80
24 47 32 60 99 03 45 02 44 75 33 53 78 36 84 20 35 17 12 50
32 98 81 28 64 23 67 10 26 38 40 67 59 54 70 66 18 38 64 70
67 26 20 68 02 62 12 20 95 63 94 39 63 08 40 91 66 49 94 21
24 55 58 05 66 73 99 26 97 17 78 78 96 83 14 88 34 89 63 72
21 36 23 09 75 00 76 44 20 45 35 14 00 61 33 97 34 31 33 95
78 17 53 28 22 75 31 67 15 94 03 80 04 62 16 14 09 53 56 92
16 39 05 42 96 35 31 47 55 58 88 24 00 17 54 24 36 29 85 57
86 56 00 48 35 71 89 07 05 44 44 37 44 60 21 58 51 54 17 58
19 80 81 68 05 94 47 69 28 73 92 13 86 52 17 77 04 89 55 40
04 52 08 83 97 35 99 16 07 97 57 32 16 26 26 79 33 27 98 66
88 36 68 87 57 62 20 72 03 46 33 67 46 55 12 32 63 93 53 69
04 42 16 73 38 25 39 11 24 94 72 18 08 46 29 32 40 62 76 36
20 69 36 41 72 30 23 88 34 62 99 69 82 67 59 85 74 04 36 16
20 73 35 29 78 31 90 01 74 31 49 71 48 86 81 16 23 57 05 54
01 70 54 71 83 51 54 69 16 92 33 48 61 43 52 01 89 19 67 48"""
all_number = all_number.replace("\n"," ").split(" ")
greater_one = 0
numerator = 0

def Main():
    Straight()
    Curve()
    print(f"The Greatest result of this solution is: {greater_one} , {numerator}")

def LineSeperateHorizontal(line_number,all_number = all_number):
    horizontal_line = []
    a = -20
    b = 0
    for j in range(0,line_number+1):
        a += 20
        b += 20
    for i in range(a,b):
        horizontal_line.append(all_number[i])
    return horizontal_line

def LineSeperateVertical(line_number,all_number = all_number):
    vertical_line = []
    for a in range(0+line_number,400+line_number,20):
        vertical_line.append(all_number[a])
    return vertical_line

def LineSeperateDown(line_number,all_number = all_number): #16
    down_line1 = []
    down_line20 = []
    if line_number < 17:
        a = line_number
        for i in range(20-line_number):
            down_line1.append(all_number[a])
            a += 21
    if line_number != 0 and line_number < 17:
        b = line_number * 20
        for i in range(20-line_number):
            down_line20.append(all_number[b])
            b += 21
    return [down_line1,down_line20]
            
def LineSeperateUp(line_number,all_number = all_number): #16
    up_line1 = []
    up_line20 = []
    line_number = 19 - line_number
    if line_number > 2:
        a = line_number
        for i in range(line_number+1):
            up_line1.append(all_number[a])
            a += 19
    if line_number != 19 and line_number > 2:
        b = line_number + (19-line_number) * 21
        for i in range(line_number + 1):
            up_line20.append(all_number[b])
            b += 19
    return [up_line1,up_line20]

def MultiplebyFour(list1,list2):
    x1 = 1
    x2 = 1
    global numerator
    global greater_one
    if len(list1) == 4 :
        numerator += 1
        for i in range(0,4):
            x1 *= int(list1[i])
    if len(list2) == 4:
        numerator += 1
        for i in range(0,4):
            x2 *= int(list2[i])
    if x1 > greater_one:
        greater_one = x1
    if x2 > greater_one:
        greater_one = x2

def Straight():
    for i in range(0,20):
        horizontal = LineSeperateHorizontal(i)
        vertical = LineSeperateVertical(i)
        a = 0
        b = 4
        while b <= 20:
            pox = horizontal[a:b]
            dox = vertical[a:b]
            MultiplebyFour(pox,dox)
            a += 1
            b += 1

def Curve():
    for i in range(0,16):
        down1 = LineSeperateDown(i)[0]
        down2 = LineSeperateDown(i)[1]
        up1 = LineSeperateUp(i)[0]
        up2 = LineSeperateUp(i)[1]
        a = 0
        b = 4
        while b <= len(down1):
            pox1 = down1[a:b]
            dox1 = up1[a:b]
            pox2 = down2[a:b]
            dox2 = up2[a:b]
            MultiplebyFour(pox1,dox1)
            MultiplebyFour(pox2,dox2)
            a += 1
            b += 1

Main()

# Other Solution Made By Cloude AI
"""
def grid_to_matrix():
    
    rows = grid.strip().split('\n')
    matrix = []
    for row in rows:
        matrix.append([int(num) for num in row.split()])
    return matrix

def check_horizontal(matrix):
    max_product = 0
    for i in range(20):
        for j in range(17):  
            product = matrix[i][j] * matrix[i][j+1] * matrix[i][j+2] * matrix[i][j+3]
            max_product = max(max_product, product)
    return max_product

def check_vertical(matrix):
    max_product = 0
    for i in range(17):  
        for j in range(20):
            product = matrix[i][j] * matrix[i+1][j] * matrix[i+2][j] * matrix[i+3][j]
            max_product = max(max_product, product)
    return max_product

def check_diagonal_right(matrix):
    max_product = 0
    for i in range(17):
        for j in range(17):
            product = matrix[i][j] * matrix[i+1][j+1] * matrix[i+2][j+2] * matrix[i+3][j+3]
            max_product = max(max_product, product)
    return max_product

def check_diagonal_left(matrix):
    max_product = 0
    for i in range(17):
        for j in range(3, 20):
            product = matrix[i][j] * matrix[i+1][j-1] * matrix[i+2][j-2] * matrix[i+3][j-3]
            max_product = max(max_product, product)
    return max_product

def find_greatest_product():
    matrix = grid_to_matrix()
    
    horizontal = check_horizontal(matrix)
    vertical = check_vertical(matrix)
    diagonal_right = check_diagonal_right(matrix)
    diagonal_left = check_diagonal_left(matrix)
    
    return max(horizontal, vertical, diagonal_right, diagonal_left)

result = find_greatest_product()
print(f"En büyük çarpım: {result}")
"""