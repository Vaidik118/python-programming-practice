import time

current = time.localtime(time.time())

y = current.tm_year
m = current.tm_mon
d = current.tm_mday

print(d, "/", m, "/", y)

if y % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")