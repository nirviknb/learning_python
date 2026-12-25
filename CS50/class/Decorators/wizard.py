class Wizard:
    def __init__(self, name):
        if not name:
            raise ValueError("Missing name")
        self.name=name

class Student(Wizard): #(Wizard): inherits all the features of the Wizard class. Wizard becomes a parent class, Student becomes a child class
    def __init__(self,name, house):
        super().__init__(name)
        if house not in ["Griffindor", "Hufflepuff"]:
            raise ValueError("Invalid house")
        self.house=house

class Professor(Wizard):#Wizard becomes the parent class, Professor becomes the child class
    def __init__(self,name, subject):
        super().__init__(name)
        if subject not in ["Science","Spells"]:
            raise ValueError("Invalid Subject")
        self.subject=subject

wizard=Wizard("Albus")
student=Student("Harry", "Griffindor")
professor=Professor("Severus", "Science")
print(wizard)