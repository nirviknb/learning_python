import re
email=input("Please enter your email address=> ")

if re.search(r"^\w+@\w+\.edu$", email):
    print("valid")
else:
    print("Invalid")