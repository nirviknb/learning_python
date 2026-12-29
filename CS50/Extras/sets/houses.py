students=[
    {"name":"Hermione", "house": "Gryffindor"},
    {"name":"Harry", "house": "Gryffindor"},
    {"name":"Ron", "house":"Gryffindor"},
    {"name":"Draco", "house":"Slytherin"},
    {"name":"Padma", "house":"Ravenclaw"},
]

houses=set()
for student in students:
    houses.add(student["house"]) #add for set(), append for list()

for house in sorted(houses):
    print(house)
