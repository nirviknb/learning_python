latte_num=int(input("How many coworkers need latte? => "))
cappucino_num=int(input("How many coworkers need cappucino? => "))

latte_cost=float(input("How much does Latte cost? => "))
cappucino_cost=float(input("How much does a cappucino cost? => "))
no_of_orders=latte_num+cappucino_num

def announce_run():
    print("I am announcing that i am headin to coffee shop! Who wants a latte or a cappucino?")

def calculate_total(latte_no,cappucino_no, latte_cost, cappucino_cost ):
    latte_total=latte_no*latte_cost
    cappucino_total=cappucino_no*cappucino_cost
    total=latte_total+cappucino_total
    print(f"{latte_no} comes to {latte_total:.2f}")
    print(f"{cappucino_no} comes to {cappucino_total:.2f}")
    print(f"Grand Total: {total:.2f}")

def reply_thanks():
    print("You are welcome!")

def coffee_run(latte_num,cappucino_num,latte_cost,cappucino_cost):
    announce_run()
    calculate_total(latte_num,cappucino_num,latte_cost,cappucino_cost)
    count=0
    while count<no_of_orders:
        reply_thanks()
        count+=1


coffee_run(latte_num,cappucino_num,latte_cost,cappucino_cost)