def main():
    fileName=input("Please enter which file you want to open => ").strip()
    while True:

        command=input(f"Please enter what you would like to do with {fileName} => ").strip().lower()
        if command=="quit":
            return

        if command=="read":
            read_student(fileName)

        elif command=="add":
            add_name(fileName)

        elif command=="remove":
            remove_item(fileName)

        else:
            print("Please enter a valid command: read, add, remove, quit")

        
def add_name(fileName):
    student_firstName = input("Please enter student first name => ").strip().title()
    student_lastName = input("Please enter student last name => ").strip().title()
    with open(fileName, "a") as file:
        file.write(f"{student_firstName},{student_lastName}\n")

def read_student(fileName):
    with open(fileName) as file:
        for line in file:
            firstName, lastName=line.rstrip().split(",")
            print(f"{firstName}'s last name is {lastName}")

def remove_item(fileName):
    item_to_remove=input("Please enter the student's first name to remove => ").strip().title()
    with open(fileName) as file:
        lines=file.readlines()

    with open(fileName, "w") as file:
        for line in lines:
            first_name=line.rstrip().split(",")[0]
            if first_name!=item_to_remove:
                file.write(line)


if __name__=="__main__":
    main()