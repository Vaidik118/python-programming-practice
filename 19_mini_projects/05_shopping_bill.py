# 19_mini_projects/05_shopping_bill.py

from datetime import datetime


def display_menu(products):
    print("\n" + "=" * 45)
    print("              PRODUCT MENU")
    print("=" * 45)
    print(f"{'Product':<20}{'Price (₹)':>15}")
    print("-" * 45)

    for name, price in products.items():
        print(f"{name:<20}{price:>15.2f}")

    print("=" * 45)


def get_positive_number(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Enter a number greater than zero.")
                continue

            return value

        except ValueError:
            print("Invalid input! Enter a valid number.")


def generate_bill(cart, products):
    subtotal = sum(
        products[name] * quantity
        for name, quantity in cart.items()
    )

    discount_rate = 0.10 if subtotal >= 1000 else 0.0
    discount = subtotal * discount_rate
    taxable_amount = subtotal - discount

    tax_rate = 0.05
    tax = taxable_amount * tax_rate
    grand_total = taxable_amount + tax

    print("\n" + "=" * 55)
    print("                   SHOPPING BILL")
    print("=" * 55)
    print("Date:", datetime.now().strftime("%d-%m-%Y %I:%M %p"))
    print("-" * 55)
    print(
        f"{'Product':<15}{'Qty':>6}{'Price':>12}"
        f"{'Total':>15}"
    )
    print("-" * 55)

    for name, quantity in cart.items():
        price = products[name]
        total = price * quantity

        print(
            f"{name:<15}{quantity:>6}"
            f"{price:>12.2f}{total:>15.2f}"
        )

    print("-" * 55)
    print(f"{'Subtotal:':>38} ₹{subtotal:>12.2f}")
    print(f"{'Discount:':>38} ₹{discount:>12.2f}")
    print(f"{'Tax (5%):':>38} ₹{tax:>12.2f}")
    print("=" * 55)
    print(f"{'GRAND TOTAL:':>38} ₹{grand_total:>12.2f}")
    print("=" * 55)
    print("             Thank you for shopping!")
    print("=" * 55)


def main():
    products = {
        "Rice": 60.00,
        "Wheat": 40.00,
        "Sugar": 45.00,
        "Milk": 30.00,
        "Oil": 150.00,
        "Tea": 120.00,
        "Biscuits": 20.00
    }

    cart = {}

    while True:
        display_menu(products)
        print("\n1. Add Product")
        print("2. View Cart")
        print("3. Remove Product")
        print("4. Generate Bill")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            name = input("Enter product name: ").strip().title()

            if name not in products:
                print("Product not found!")
                continue

            quantity = get_positive_number("Enter quantity: ")

            if not quantity.is_integer():
                print("Quantity must be a whole number.")
                continue

            quantity = int(quantity)
            cart[name] = cart.get(name, 0) + quantity

            print(f"{quantity} unit(s) of {name} added to cart.")

        elif choice == "2":
            if not cart:
                print("Your cart is empty.")
                continue

            print("\nYour Cart:")

            for name, quantity in cart.items():
                total = products[name] * quantity
                print(f"{name}: {quantity} × ₹{products[name]:.2f} = ₹{total:.2f}")

            subtotal = sum(
                products[name] * quantity
                for name, quantity in cart.items()
            )
            print(f"Subtotal: ₹{subtotal:.2f}")

        elif choice == "3":
            name = input("Enter product name to remove: ").strip().title()

            if name in cart:
                del cart[name]
                print(f"{name} removed from cart.")
            else:
                print("Product is not in your cart.")

        elif choice == "4":
            if not cart:
                print("Your cart is empty!")
                continue

            generate_bill(cart, products)
            break

        elif choice == "5":
            print("Thank you for visiting!")
            break

        else:
            print("Invalid choice! Choose from 1 to 5.")


if __name__ == "__main__":
    main()