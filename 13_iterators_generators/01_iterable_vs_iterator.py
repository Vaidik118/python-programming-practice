# 01_iterable_vs_iterator.py

# Iterable: a collection that can be iterated over
numbers = [10, 20, 30, 40, 50]

print("Iterable:")
for number in numbers:
    print(number)

# Create an iterator
iterator = iter(numbers)

print("\nIterator:")
print(next(iterator))
print(next(iterator))
print(next(iterator))

# Continue reading remaining values
print("\nRemaining values:")
for number in iterator:
    print(number)

# Demonstrate iterator exhaustion
try:
    print(next(iterator))
except StopIteration:
    print("Iterator has no more values.")

# Create a fresh iterator
new_iterator = iter(numbers)
print("\nFresh iterator:", next(new_iterator))