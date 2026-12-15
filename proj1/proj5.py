import random
word=input("Enter the word you want to shuffle: ")
distributed=list(word)
random.shuffle(distributed)
joined="".join(distributed)
print(joined)
