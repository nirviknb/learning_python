import csv
name=input("Please enter your name=> ")
home=input("Please enter your home=> ")

with open("students.csv", "a") as file:
    writer=csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})