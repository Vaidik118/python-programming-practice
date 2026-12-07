# 03_generator.py

def number_generator(start, end):
    current = start

    while current <= end:
        yield current
        current += 1


# Create a generator
numbers = number_generator(1, 5)

# Read values from the generator
for number in numbers:
    print(number)


# Generator with squares
def square_generator(n):
    for number in range(1, n + 1):
        yield number ** 2


print("\nSquares:")

for square in square_generator(5):
    print(square)


# Generator expression
squares = (number ** 2 for number in range(1, 6))

print("\nGenerator expression:")

for square in squares:
    print(square)