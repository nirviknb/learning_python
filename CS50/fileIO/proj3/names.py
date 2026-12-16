name=input("What is your name? ")

with open("names.txt", "a") as file: #file is the variable for file which is being opened.
    #after this indentation functions finishes, the file will close automatically because of the with..as function
    file.write(f"{name}\n")

with open("names.txt", "r") as file:
    for line in file:
        print(f"Hello {line}".rstrip())

