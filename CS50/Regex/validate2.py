import re
email=input("Please enter your email address=> ")

if re.search(r"^\w+@\w+\.edu$", email):
    # "\w" : [a-zA-Z0-9_] any word character
    print("valid")
else:
    print("Invalid")