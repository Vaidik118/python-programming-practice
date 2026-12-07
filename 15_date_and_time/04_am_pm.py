import time

current = time.localtime(time.time())
h = current.tm_hour

if 0 <= h <= 12:
    print(h, "AM")
elif 13 <= h <= 24:
    print(h, "PM")