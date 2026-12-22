\d decimal digit
\D not a decimal digit
\s whitespace characters
\S not a whitespace character
\w word character ... as well as numbers and the underscore
\S not a word character
r"..." raw string: Tells python not to treat backslashes as escape sequences before handling the string to re
"." Any character (Except \n): First character of the username/local part
"+" One or more : Repeats the precveding . 1+ times, so the username can't be empty
"\." : Escaped the literal dot
"^" Star of string anchor: Nothing can precede the first character of the username
"$" End of string anchor: Nothing can follow edu(Except an optional trailing \n in some re modes)
[^@] Anycharacter except "@"
[a-zA-z0-9_] set of characters allowed: a-z, A-z, 0-9, and underscore _


A|B : A or B
(...) a group
(com|edu|gov|net) 
(?:...) non-capturing version

re.IGNORECASE: the no matter what the input is, the input's case will be ignored, it will be treaterd case insensitively
re.MULTILINE: If user's input is multiple lines/paragraph
re.DOTALL

usecase:
re.search(r"^\w+@\w+\.edu$", email, re.IGNORECASE)