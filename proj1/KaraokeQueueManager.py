queue=[("Annie", "Dancing Queen"), ("Allen", "Country Roads")]

def show_queue(queue):
    if len(queue)>0:
        print("="*40)
        print("Current Queue:")
        for i, item in enumerate(queue):
            singer, song=item
            print(f"{i+1}. {singer.title()} - {song.title()}")
        print("="*40)

        print()
    
    print("Options: add/remove/move/quit/next")

def prompt_for_singer():
    singer=input("Please enter the singer name=> ").strip().title()
    song=input("Please enter the song name=> ").strip().title()
    return singer, song

def add_singer(queuelist, singerSong):
    singer, song=singerSong
    if not singer=="":
        queuelist.append((singer, song))
        print(f"{singer} was added to the queue")

    else:
        print("please enter a valid name and song")

def remove_singer(queuelist):
    if(len(queuelist)<=0):
            print("There is no participant in the queue")

    else:
        singer=input("Who do you want to remove? => ").strip().title()
        print()
        for item in queuelist:
            singer_name, song=item
            if singer_name==singer:
                queuelist.remove(item)
                print(f"{singer} - {song} has been removed from the queue")
                return True
        print(f"There is no one named {singer}")
        return False

def next_singer(queue):
    if len(queue)<=0:
        print("The queue is currently empty")

    else:
        removed=queue.pop(0)
        name, song=removed
        print(f"{name} is the next singer who will be singing {song}")

def move_to_destination(queue):
    if not queue:
        print("The queue is currently empty")
        return
    if len(queue)<=1:
        print("There are not enough participants to move anyone.")
        return 
    singer =input("Please enter the singer you want to move=> ").strip().title()

    try:
        pos=int(input(f"Please enter which position the singer should be moved between 1 - {len(queue)}=> "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if pos<1 or pos>len(queue):
        print("Please enter a position between 1 and {len(queue)}")

    destination=pos-1
    print()

    for index, item in enumerate(queue):
        singer_name, song=item
        if(singer_name==singer):
            removed_item=queue.pop(index)
            queue.insert(destination, removed_item)
            print(f"{singer} has been moved to {destination+1} position")
            return

    print(f"{singer} is not in the queue")

def run_app(queue):
    print("="*40)
    print("Welcome to sing out: A Karaoke queue manager")
    print("="*40)

    is_running=True
    while is_running:
        show_queue(queue)
        
        command=input("> ").strip().lower()

        if(command=="quit"):
            is_running=False
            print("Goodnight")

        elif(command=="add"):
            add_singer(queue, prompt_for_singer())

        elif(command=="remove"):
            remove_singer(queue)

        elif(command=="next"):
            next_singer(queue)

        elif(command=="move"):
            move_to_destination(queue)

        else:
            print("Unrecognized command. Please try again")
        

run_app(queue)