# 19_mini_projects/04_stock_manager.py


def display_menu():
    print("\n" + "=" * 35)
    print("         STOCK MANAGER")
    print("=" * 35)
    print("1. Add New Product")
    print("2. Add Stock")
    print("3. Remove Stock")
    print("4. View All Products")
    print("5. Search Product")
    print("6. Calculate Total Stock Value")
    print("7. Exit")
    print("=" * 35)


def add_product(stock):
    name = input("Enter product name: ").strip()

    if not name:
        print("Product name cannot be empty.")
        return

    name = name.title()

    if name in stock:
        print("Product already exists!")
        return

    try:
        quantity = int(input("Enter initial quantity: "))
        price = float(input("Enter price per unit: "))

        if quantity < 0 or price < 0:
            print("Quantity and price cannot be negative.")
            return

    except ValueError:
        print("Invalid input! Enter valid numbers.")
        return

    stock[name] = {
        "quantity": quantity,
        "price": price
    }

    print(f"{name} added successfully!")


def add_stock(stock):
    name = input("Enter product name: ").strip().title()

    if name not in stock:
        print("Product not found!")
        return

    try:
        quantity = int(input("Enter quantity to add: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

    except ValueError:
        print("Enter a valid integer.")
        return

    stock[name]["quantity"] += quantity

    print(f"{quantity} units added to {name}.")
    print(f"Current stock: {stock[name]['quantity']}")


def remove_stock(stock):
    name = input("Enter product name: ").strip().title()

    if name not in stock:
        print("Product not found!")
        return

    try:
        quantity = int(input("Enter quantity to remove: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

    except ValueError:
        print("Enter a valid integer.")
        return

    if quantity > stock[name]["quantity"]:
        print("Insufficient stock!")
        print(f"Available quantity: {stock[name]['quantity']}")
        return

    stock[name]["quantity"] -= quantity

    print(f"{quantity} units removed from {name}.")
    print(f"Remaining stock: {stock[name]['quantity']}")


def view_stock(stock):
    if not stock:
        print("No products available.")
        return

    print("\n" + "-" * 65)
    print(f"{'Product':<20}{'Quantity':<12}{'Unit Price':<15}{'Stock Value':<15}")
    print("-" * 65)

    for name, details in stock.items():
        quantity = details["quantity"]
        price = details["price"]
        value = quantity * price

        print(
            f"{name:<20}"
            f"{quantity:<12}"
            f"₹{price:<14.2f}"
            f"₹{value:<14.2f}"
        )

    print("-" * 65)


def search_product(stock):
    name = input("Enter product name to search: ").strip().title()

    if name not in stock:
        print("Product not found!")
        return

    product = stock[name]

    print("\nProduct Details")
    print("-" * 25)
    print(f"Name      : {name}")
    print(f"Quantity  : {product['quantity']}")
    print(f"Unit Price: ₹{product['price']:.2f}")
    print(f"Stock Value: ₹{product['quantity'] * product['price']:.2f}")


def calculate_stock_value(stock):
    total_value = sum(
        product["quantity"] * product["price"]
        for product in stock.values()
    )

    print(f"Total stock value: ₹{total_value:.2f}")


def main():
    stock = {}

    while True:
        display_menu()

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_product(stock)

        elif choice == "2":
            add_stock(stock)

        elif choice == "3":
            remove_stock(stock)

        elif choice == "4":
            view_stock(stock)

        elif choice == "5":
            search_product(stock)

        elif choice == "6":
            calculate_stock_value(stock)

        elif choice == "7":
            print("Thank you for using Stock Manager!")
            break

        else:
            print("Invalid choice! Select a number from 1 to 7.")


if __name__ == "__main__":
    main()