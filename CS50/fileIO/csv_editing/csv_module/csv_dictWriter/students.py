import csv
name=input("Whats your name? ")
home=input("Where is your home? ")


with open("students.csv", "a", newline="") as file:
    writer=csv.writer(file)
    writer.writerow([name, home])