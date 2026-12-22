class Student():
    def __init__(self, first, middle, last, house):
        if not first:
            raise ValueError("Missing name")
        if house not in["Griffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self.first=first
        self.middle=middle
        self.last=last
        self.house=house

def main():
    student=get_student()
    print(f"{student.first} {student.middle} {student.last} is in {student.house}")

def get_student():
    first_name=input("first: ")
    middle_name=input("middle name: ")
    last_name=input("last name: ")
    house=input("house: ")
    return Student(first_name, middle_name, last_name, house)

if __name__ == "__main__":
    main()