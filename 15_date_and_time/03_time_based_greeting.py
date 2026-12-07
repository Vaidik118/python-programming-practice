import time

current = time.localtime(time.time())
h = current.tm_hour

if 5 <= h <= 12:
    print("Good morning")
elif 17 <= h <= 20:
    print("Good evening")
elif h > 20:
    print("Good evening")