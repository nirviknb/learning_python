try:
    hotdog_num=int(input("Please enter how many hotdogs you can eat=> "))
    if hotdog_num>1 and not hotdog_num=="":
        print(f"Signed up for {hotdog_num} hot dogs. Good luck!")
except ValueError:
    print("You need a number to signup")