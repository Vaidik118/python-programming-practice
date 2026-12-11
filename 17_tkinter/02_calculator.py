# 02_calculator.py

import tkinter as tk
from tkinter import messagebox


def calculate(operation):
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())

        if operation == "/" and num2 == 0:
            messagebox.showerror("Error", "Cannot divide by zero.")
            return

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            result = num1 / num2

        result_label.config(text=f"Result: {result:g}")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers."
        )


root = tk.Tk()
root.title("Python Calculator")
root.geometry("350x300")
root.resizable(False, False)

tk.Label(root, text="First Number:").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Second Number:").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

button_frame = tk.Frame(root)
button_frame.pack(pady=15)

tk.Button(
    button_frame, text="+",
    width=5, command=lambda: calculate("+")
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame, text="-",
    width=5, command=lambda: calculate("-")
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame, text="×",
    width=5, command=lambda: calculate("*")
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame, text="÷",
    width=5, command=lambda: calculate("/")
).grid(row=0, column=3, padx=5)

result_label = tk.Label(
    root,
    text="Result: ",
    font=("Arial", 14, "bold")
)
result_label.pack(pady=10)

root.mainloop()