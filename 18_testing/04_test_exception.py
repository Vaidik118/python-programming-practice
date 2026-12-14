# 18_testing/04_test_exception.py

import unittest


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be greater than zero")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount


class TestExceptions(unittest.TestCase):

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_invalid_withdrawal_amount(self):
        with self.assertRaises(ValueError):
            withdraw(1000, -100)

    def test_insufficient_balance(self):
        with self.assertRaises(ValueError):
            withdraw(500, 1000)

    def test_successful_withdrawal(self):
        self.assertEqual(withdraw(1000, 300), 700)

    def test_valid_division(self):
        self.assertEqual(divide(10, 2), 5)


if __name__ == "__main__":
    unittest.main()