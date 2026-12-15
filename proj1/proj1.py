event_name=input("What was the event? ")
cost=float(input("What was the cost? "))
service_charge=float(input("What was the service charge in percent(%)? "))
group_size=int(input("How many people were there? "))
tip_amount=(cost)*(service_charge/100)
grand_total=cost +tip_amount
total_per_person=grand_total/group_size

print("Welcome to PayUp")
print(f"Here's breakdown for {event_name}")
print()
print(f"Cost: {cost:.2f}")
print(f"Service Charge: {service_charge} %")
print(f"Group Size: {group_size}")
print(f"Grand total: {grand_total:.2f}")
print();
print(f"Each person must PayUp: {total_per_person}")