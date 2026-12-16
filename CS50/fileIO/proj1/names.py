name=input("What is your name? ")

file=open("names.txt", "w") #open or create a new file called names.txt
file.write(name) #write the variable value of name into the file
file.close() #close the file