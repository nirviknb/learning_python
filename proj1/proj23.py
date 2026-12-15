waitlist=["bruh"]
def call_next(waitlist):
    if len(waitlist):
        name=waitlist[0]
        print(f"Now seating:{name}")

    else:
        print("There is no one in the waitlist")
call_next(waitlist)