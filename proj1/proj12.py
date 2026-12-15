lobby=[]
players_count=1
lobby_capacity=5
while players_count<=lobby_capacity:
    players=input("Enter Players name: ")
    lobby.append(players)
    players_count+=1

print(lobby)