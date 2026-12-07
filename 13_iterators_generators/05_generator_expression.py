# 05_generator_expression.py

# Example 1: Generator expression for squares
squares = (number ** 2 for number in range(1, 6))

for square in squares:
    print(square)


# Example 2: Generate even numbers
even_numbers = (number for number in range(1, 11) if number % 2 == 0)

print("\nEven Numbers:")

for number in even_numbers:
    print(number)


# Example 3: Sum using a generator expression
total = sum(number ** 2 for number in range(1, 6))

print("\nSum of squares:", total)


# Example 4: Use next() with a generator expression
numbers = (number * 10 for number in range(1, 4))

print("\nNext values:")
print(next(numbers))
print(next(numbers))
print(next(numbers))