students=[
    {"name":"Hermione", "house": "Gryffindor"},
    {"name":"Harry", "house": "Gryffindor"},
    {"name":"Ron", "house": "Gryffindor"},
    {"name":"Draco", "house": "Slytherin"},
]

def is_griffindors(s):
    return s["house"]=="Gryffindor"

gryffindors=filter(is_griffindors, students)

for gryffindor in sorted(gryffindors, key=lambda s:s["name"]):
    print(gryffindor["name"])