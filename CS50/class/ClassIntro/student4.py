class Student:
    def __init__(self, name, house, patronus):
        if not name:
            raise("Missing name")
        if house not in ["Griffindor", "Hufflepuff"]:
            raise("Invalid house")
        self.name=name
        self.house=house
        self.patronus=patronus

    def __str__(self):
        return f"{self.name} from {self.house} as a {self.patronus}"

    def charm(self):
        match self.patronus:
            case "Stag":
                return "🐴"
            case "Otter":
                return "🦦"
            case "Jack":
                return "🐶"
            case _:
                return "🪄"

def main():
    student=get_student()
    print("Expecto Patronum!")
    print(student)
    print(student.charm())

def get_student():
    name=input("Name: ")
    house=input("house: ")
    patronus=input("patronus: ")
    return Student(name, house, patronus)

if __name__=="__main__":
    main()
