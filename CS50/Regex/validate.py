import re
email=input("What's your email? ").strip()

if re.search(r"^[a-zA-Z0-9_][^@]+@[a-zA-Z0-9_].+\.edu$", email):
    # r"..." raw string: Tells python not to treat backslashes as escape sequences before handling the string to re
    #"." Any character (Except \n): First character of the username/local part
    # "+" One or more : Repeats the precveding . 1+ times, so the username can't be empty
    # "\." : Escaped the literal dot
    # "^" Star of string anchor: Nothing can precede the first character of the username
    #"$" End of string anchor: Nothing can follow edu(Except an optional trailing \n in some re modes)
    #[^@] Anycharacter except "@"
    #[a-zA-z0-9_] set of characters allowed: a-z, A-z, 0-9, and underscore _
    print("Valid")
else:
    print("Invalid")