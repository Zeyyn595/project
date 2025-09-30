import time

def animate_line(text, delay=0.08):
    for c in text :
        print(c, end='', flush=True)
        time.sleep(delay)
    print()
    
lyrics = [
    ("met alot of people,nobody fells like you", 0),
    ("so please dont break my heart", 5),
    ("don't tear me apart", 8),
    ("i know how it starts", 10.5),
    ("trust me, i've broken broken before", 13),
    ("dont break me again", 16),
    ("i am delicate", 19),
]
       
start_time = time.time() 
for line, lyrics_time in lyrics:
        while time.time() - start_time < lyrics_time:
            time.sleep(0.1)
        animate_line(line, delay=0.06)
