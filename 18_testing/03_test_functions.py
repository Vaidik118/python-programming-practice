# 18_testing/03_test_functions.py


def add(a, b):
    return a + b


def is_even(number):
    return number % 2 == 0


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_is_even():
    assert is_even(4) is True
    assert is_even(7) is False
    assert is_even(0) is True


def test_add_with_negative_numbers():
    assert add(-5, -3) == -8


if __name__ == "__main__":
    test_add()
    test_is_even()
    test_add_with_negative_numbers()

    print("All tests passed!")