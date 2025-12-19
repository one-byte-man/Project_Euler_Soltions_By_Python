# Problem 19

def Main():
    week = Years()
    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    for i,j in enumerate(days,0):
        print("{:<10}: {}".format(j,week[i]))
    

def Years():
    month = [31,28,31,30,31,30,31,31,30,31,30,31] # Her ay kaç gün çekiyor
    week = [0,0,0,0,0,0,0] # Hangi günler kaç defa Ayın 1'ine denk gelmektedir.
    day = 0   #İlk gün pazartesi (0-pzt 1-sal ...)

    for year in range(1900,2001):
        if isLeapYear(year): month[1] = 29
        else: month[1] = 28
        for i in month:
            day += i
            day = day % 7
            if year >= 1901 and year <= 2000:
                week[day] += 1
    
    return week

def isLeapYear(year):
    if year%100 == 0:
        if year%400 == 0: return True
        else: return False
    else:
        if year%4 == 0: return True
        else : return False

Main()