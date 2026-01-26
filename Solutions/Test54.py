# My System Logic (tours) 3D list
# [1.[[..1st hand...],[..2nd hand...]] , 2.[[..1st hand...],[..2nd hand...]] ... 1000.[[..1st hand...],[..2nd hand...]]]


# WILL BE RESOLVED NEXT !!!

def ReadFile(path):
    tours = []
    with open(path) as file:
        for tour in file:
            tour = tour.strip('\n').split(' ')
            hand1,hand2= [],[]
            for card in range(0,5):
                hand1.append(tour[card])
                hand2.append(tour[card+5])
            tour = [hand1,hand2]
            tours.append(tour)
    return tours


def main():
    path = "Project_Euler_Soltions_By_Python\\Solutions\\Texts_Files\\poker.txt"
    tours = ReadFile(path)

main()