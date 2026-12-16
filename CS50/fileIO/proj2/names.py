name=input("What is your name? ")
file=open("names.txt", "a") #"a" appends an element to the file's content 
file.write(f"{name}\n")
file.close()