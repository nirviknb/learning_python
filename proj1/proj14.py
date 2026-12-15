import random

def roll_dice():
    roll=random.randint(1, 6)
    print(roll)

def roll_twice():
    roll_dice()
    roll_dice()

def welcome_user():
    print()
    print("Welcome to the game")
    print()

def start_app():
    welcome_user()
    roll_twice()
    roll_dice()

start_app()