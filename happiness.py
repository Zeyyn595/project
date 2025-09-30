import time

def animate_line(text, delay=0.08):
    for c in text :
        print(c, end='', flush=True)
        time.sleep(delay)
    print()
    
lyrics = [
    ("cause i am the one", 0),
    ("who's waited this long", 3),
    ("and i am the one", 6.5),
    ("that might get it wrong", 10),
    ("and i'll be the one", 13),
    ("that will love you", 15),
    ("the way i'm supposed to", 18),
    ("girl", 22),
    ("ohh", 24.5),
]
       
start_time = time.time() 
for line, lyrics_time in lyrics:
        while time.time() - start_time < lyrics_time:
            time.sleep(0.1)
        animate_line(line, delay=0.1)