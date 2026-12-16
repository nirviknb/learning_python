import csv 
students=[]
with open("students.csv") as file:
    reader=csv.DictReader(file)
    #When using DictReader, the csv file will have a headers row which will define the contents of its columns. eg: name,home
    #When a user changes the placement of the rows from name,home to home, name: dictReader will handle the changes without any changes need to be made in the py file
    for row in reader:
        students.append({"name":row["name"], "home":row["home"]})


for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")