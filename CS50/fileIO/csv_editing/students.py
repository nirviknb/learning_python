students=[]
with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student={"name": name, "house":house}
        students.append(student)

    for student in sorted( students, key=lambda student: student["name"]):
        #lambda is used for anonymous function   ^ this student is a parameter for the anonymous function 
        print(f"{student["name"]} is in {student["house"]}")