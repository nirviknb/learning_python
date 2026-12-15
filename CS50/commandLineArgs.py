import sys

try:
    print(f"Hello my name is {sys.argv[1]}")

except IndexError:
    print("Too few arguments")

#PS D:\python\CS50> python commandLineArgs.py bruh
#bruh