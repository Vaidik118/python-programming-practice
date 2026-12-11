# 06_time_difference.py

import time

start_time = time.perf_counter()

name = input("Enter your name: ")

end_time = time.perf_counter()

time_taken = end_time - start_time

print(f"Hello, {name}!")
print(f"Time taken: {time_taken:.2f} seconds")