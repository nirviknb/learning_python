songs=int(input("Enter number of songs: "))
delete_songs=int(input("How many songs do you want to delete? "))
print(f"There are {songs-delete_songs} songs left")

ticket_cost=int(input("Cost of the movie ticket is? "))
ticket_num=int(input("How many ticket are you buying? "))
print(f"The total cost is {ticket_cost*ticket_num}")

stickers_num=int(input("How may stickers do you have? "))
friends_num=int(input("How many friends? "))
print(f"Each person will get {stickers_num/friends_num} stickers")