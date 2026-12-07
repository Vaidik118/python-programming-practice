# 01_current_date_time.py

from datetime import datetime

current = datetime.now()

print("Current Date and Time:", current)
print("Year:", current.year)
print("Month:", current.month)
print("Day:", current.day)
print("Hour:", current.hour)
print("Minute:", current.minute)
print("Second:", current.second)

print("Formatted Date:", current.strftime("%d-%m-%Y"))
print("Formatted Time:", current.strftime("%I:%M:%S %p"))
print("Day Name:", current.strftime("%A"))
print("Month Name:", current.strftime("%B"))
