import sys
if len(sys.argv)<2:
    sys.exit("Too few arguments")

for arg in sys.argv[1:]: #if user inputs python clArgs.py blag clack nack. argv[1:] selects position 1 to the end position for the loop
    print(f"hello, my name is: {arg}")

print("List 2")
for arg in sys.argv[0:3]: # if user inputs 3 elements after the file name only file name and next two items will be selected
    print(f"This is a list with an element: {arg}")

print("list 3")
for arg in sys.argv[1:-1]:# here the list starts from first item after filename up to second last element`
    print(f"This is the third list: {arg}")