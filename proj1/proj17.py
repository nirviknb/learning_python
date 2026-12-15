def room_area(length, width):
    area=length*width
    return area
length=int(input("Enter length=> "))
width=int(input("Enter width=> "))
area=room_area(length, width)
print(f"the room is {area} sq.feet")

def add_tax(price):
    added=(price*0.8)+price
    return added
price=int(input("Enter price=> "))
added=add_tax(price)
print(f"With tax, that comes to ${added}")

def full_name(first, last):
    fullname=first + " " +last
    return fullname

def greet(first, last):
    return f"Welcome {full_name(first, last)}"
user_first=input("Enter first name=> ")
user_last=input("Enter last name=> ")
print(greet(user_first, user_last))