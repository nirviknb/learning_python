word1=input("The first word: ")
word2=input("The second word: ")
sorted1=sorted(word1)
sorted2=sorted(word2)
if sorted1 == sorted2:
    print(f"{word1} & {word2} are anagrams")
    
else:
    print(f"{word1} & {word2} are not anagrams")