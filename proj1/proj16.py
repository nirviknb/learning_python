def add_numbers(a, b):
    print(a+b)
import random
def scramble(word):
    letters=list(word.lower().strip())
    random.shuffle(letters)
    return "".join(letters)
enter=input("enter the word=> ")
print(scramble(enter))