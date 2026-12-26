def meow(n: int, m:str)->str:
    """
    print a word(m) n times

    :param n: Number of times to meow
    :type n: int
    param m: String to be printed
    :type m: str
    raise TypeError: If n is not an int or m is not a string
    :return: A string of m, n number of times, one per line
    :rtype: str
    
    When commenting about a function, we should use the three doublequote in the function's first line as per conventions
    format:
    :param param1: Usecase
    :type param1: Type
    :raise ErrorType: Reason of error
    :return: Expected return explained
    :rtype: ReturnResultType
    """
    return f"{m}\n" * n
        

numbers: int=int(input("Number: "))
word:str=input("Word: ")
meows:str=meow(numbers, word)
print(meows, end="")