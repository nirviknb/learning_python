import random
word_bank = [
    ("standup", "Every .morning, our fifteen-minute ____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a ____ error."),
    ("debug", "I spent four hours trying to ____ my code. Turns out I was missing comma."),
    ("deploy", "It's Friday at 5pm, definitely the best time to ____ new code."),
    ("bandwidth", "Sorry boss, I can't take on more work. I just don't have the ___ "),
    ("meeting", "That ninety-minute ____ could have been an email."),
    ("deadline", "Of course we'll hit the ___, no problem! Well, within a couple of days. Maybe a week."),
    ("backup", "We finally made a ____ of everything, the day after the laptop died."),
    ("server", "I'm getting a 500 error, which means the ___ is down again."),
    ("prototype", "It's just an early ____, so please ignore that clicking anywhere crashes it."),
]

completed_rounds=[]
round=1
rounds_num=5
score=0
while round<=rounds_num:
    
    item=random.choice(word_bank)
    while item in completed_rounds:
        item=random.choice(word_bank)

    completed_rounds.append(item)
    word, hint=item
    distribute=list(word)
    random.shuffle(distribute)
    scrambled="".join(distribute)
    print(f"Round: {round}/{rounds_num}")
    print(f"Scrambled word: {scrambled}")

    


    guess=input("Enter your guess: ").strip().lower()

    if guess=="hint":
        print(f"hint: {hint}")
        guess=input("Enter your guess: ").strip().lower()

    if guess=="quit":
        print("Quitting Game...")
        print(f"You finished {round-1} rounds")
        print("Thanks  for playing")
        break    

    if guess=="skip":
        print(f"Skipped! The word was {word}")
        round+=1

    elif guess==word:
        print("Correct")
        round+=1
        score+=1
        
    else:
        print(f"Wrong! The word was {word}")
        break

print("You have completed the game")
print(f"Your score is {score}/5")

if score==5:
    print("Flawless")
if score==4:
    print("Near Perfect")
if score==3:
    print("Good effort")
if score<3:
    print("Try again for better results")
    
 
