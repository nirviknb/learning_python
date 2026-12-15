import random
player1=input("player 1: ")
player2=input("player 2: ")
player3=input("player 3: ")
player4=input("player 4: ")

order=[player1, player2, player3, player4]
random.shuffle(order)
print(order)
print(f"{random.choice(order)} deals first");