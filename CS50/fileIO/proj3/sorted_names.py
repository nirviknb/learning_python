names=[]
with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())
print("sorted")
for name in sorted(names):
    print(f"hello, {name}")
print("reverse sort")
for name in sorted(names, reverse=True):
    print(f"hello, {name}")