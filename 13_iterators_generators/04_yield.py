# 04_yield.py

# Example 1: Using yield
def count_numbers(n):
    for number in range(1, n + 1):
        yield number


for number in count_numbers(5):
    print(number)


# Example 2: Yield squares
def square_numbers(n):
    for number in range(1, n + 1):
        yield number ** 2


print("\nSquares:")

for square in square_numbers(5):
    print(square)


# Example 3: Yield multiple values
def student_details():
    yield "Vaidik"
    yield 21
    yield "Python Developer"


print("\nStudent Details:")

for detail in student_details():
    print(detail)


# Example 4: Access values using next()
def colors():
    yield "Red"
    yield "Green"
    yield "Blue"


color_iterator = colors()

print("\nColors:")
print(next(color_iterator))
print(next(color_iterator))
print(next(color_iterator))