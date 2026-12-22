import random
class Hat:
    houses=["Griffindor", "Hufflepuff"]

    @classmethod
    def  sort(cls, name):
        print(name, "is in", random.choice(cls.houses))

Hat.sort("Harry")