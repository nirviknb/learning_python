def main():
    print()
    sort_by_first_alphabetically()
    print()
    sort_by_first_reversed()
    print()
    sort_by_house_alphabetically()


students=[]
with open("students.csv") as file:
    for line in file:
        name, house=line.rstrip().split(",")
        student={"name": name, "house": house}
        students.append(student)

def get_name(student):
    return student["name"]

def sort_by_first_alphabetically():
    for student in sorted(students, key=get_name):
        print(f"{student['name']} is in {student['house']}")

def sort_by_first_reversed():
    for student in sorted(students, key=get_name, reverse=True):
        print(f"{student['name']} is in {student['house']}")

def get_house(student):
    return student["house"]

def sort_by_house_alphabetically():
    for student in sorted(students, key=get_house):
        print(f"{student['name']} is in {student['house']}")

if __name__=="__main__":
    main()