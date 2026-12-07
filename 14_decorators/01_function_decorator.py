# 01_function_decorator.py

from functools import wraps


def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function is starting.")

        result = func(*args, **kwargs)

        print("Function is finished.")
        return result

    return wrapper


@my_decorator
def greet(name):
    print(f"Hello, {name}!")


@my_decorator
def add(a, b):
    return a + b


greet("Vaidik")

print()

result = add(10, 5)
print("Sum:", result)