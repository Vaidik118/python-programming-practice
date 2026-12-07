# 03_real_world_decorator.py

import time
from functools import wraps


def execution_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            end = time.perf_counter()
            print(f"{func.__name__} took {end - start:.4f} seconds")

    return wrapper


def log_function_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        return func(*args, **kwargs)

    return wrapper


@execution_time
@log_function_call
def calculate_sum(n):
    total = 0

    for number in range(1, n + 1):
        total += number

    return total


@execution_time
@log_function_call
def greet(name):
    print(f"Hello, {name}!")


result = calculate_sum(100000)
print("Sum:", result)

greet("Vaidik")