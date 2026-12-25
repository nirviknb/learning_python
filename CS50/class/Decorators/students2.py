def main():
    student=Student.get()
    print(student)

class Student:
    def __init__(self, name, house):
        self.name=name
        self.house=house

    def __str__(self):
        return f"{self.name} from {self.house}"

    @classmethod
    # Without @classmethod decorator: I would need to create a student first to input a student's details
    # with classmethod decorator: I can create a student with details of the student directly, without creating a student separately
    def get(cls):
        name=input("Name: ")
        house=input("House: ")
        return cls(name, house)


if __name__=="__main__":
    main()