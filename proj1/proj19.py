lineup=[
    ("The wailers", "raggae", 45),
    ("Daft Punk", "electronic", 90),
    ("Adele", "pop", 60),
    ("Metallica", "metal", 100)
]

for performance in lineup:
    band, genre, minutes=performance
    if minutes>=90:
        print(f"{band} {genre} plays a long set: {minutes} minutes")
    else:
        print(f"{band} ({genre}) plays for {minutes} minutes")
