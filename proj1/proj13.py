entrants=["a", "b", "c", "d", "e"]
winners=["b", "d"]
import random
pick=random.choice(entrants)

while pick in winners:
    print(pick)
    pick=random.choice(entrants)
    

print(f"Next call: {pick}")
winners.append(pick)
print(winners)