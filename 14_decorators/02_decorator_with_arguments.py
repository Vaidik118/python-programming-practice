# 02_decorator_with_arguments.py

from functools import wraps


def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None

            for _ in range(times):
                result = func(*args, **kwargs)

            return result

        return wrapper

    return decorator


@repeat(3)
def greet(name):
    print(f"Hello, {name}!")


@repeat(2)
def welcome():
    print("Welcome to Python!")


greet("Vaidik")

print()

welcome()