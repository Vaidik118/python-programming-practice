# 18_testing/01_assert.py

def calculate_average(marks):
    assert isinstance(marks, list), "marks must be a list"
    assert len(marks) > 0, "marks cannot be empty"
    assert all(0 <= mark <= 100 for mark in marks), (
        "marks must be between 0 and 100"
    )

    return sum(marks) / len(marks)


marks = [85, 90, 78]
print("Average:", calculate_average(marks))

# Uncomment to test an assertion failure:
# print(calculate_average([]))