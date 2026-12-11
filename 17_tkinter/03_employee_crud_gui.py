# 03_employee_crud_gui.py

import tkinter as tk
from tkinter import ttk, messagebox


employees = []
next_id = 1


def refresh_table():
    for item in employee_table.get_children():
        employee_table.delete(item)

    for employee in employees:
        employee_table.insert(
            "",
            "end",
            iid=str(employee["id"]),
            values=(
                employee["id"],
                employee["name"],
                employee["salary"],
                employee["department"]
            )
        )


def clear_fields():
    entry_name.delete(0, tk.END)
    entry_salary.delete(0, tk.END)
    entry_department.delete(0, tk.END)


def get_form_data():
    name = entry_name.get().strip()
    salary_text = entry_salary.get().strip()
    department = entry_department.get().strip()

    if not name or not salary_text or not department:
        messagebox.showwarning("Warning", "Please fill in all fields.")
        return None

    try:
        salary = float(salary_text)

        if salary < 0:
            messagebox.showwarning(
                "Invalid Salary",
                "Salary cannot be negative."
            )
            return None

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid salary."
        )
        return None

    return name, salary, department


def add_employee():
    global next_id

    data = get_form_data()

    if data is None:
        return

    name, salary, department = data

    employee = {
        "id": next_id,
        "name": name,
        "salary": salary,
        "department": department
    }

    employees.append(employee)
    next_id += 1

    refresh_table()
    clear_fields()

    messagebox.showinfo("Success", "Employee added successfully!")


def select_employee(event=None):
    selected = employee_table.selection()

    if not selected:
        return

    values = employee_table.item(selected[0], "values")

    clear_fields()

    entry_name.insert(0, values[1])
    entry_salary.insert(0, values[2])
    entry_department.insert(0, values[3])


def update_employee():
    selected = employee_table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select an employee to update."
        )
        return

    data = get_form_data()

    if data is None:
        return

    employee_id = int(selected[0])
    name, salary, department = data

    for employee in employees:
        if employee["id"] == employee_id:
            employee["name"] = name
            employee["salary"] = salary
            employee["department"] = department
            break

    refresh_table()
    clear_fields()

    messagebox.showinfo("Success", "Employee updated successfully!")


def delete_employee():
    selected = employee_table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select an employee to delete."
        )
        return

    employee_id = int(selected[0])

    employees[:] = [
        employee
        for employee in employees
        if employee["id"] != employee_id
    ]

    refresh_table()
    clear_fields()

    messagebox.showinfo("Success", "Employee deleted successfully!")


# Create the application window
root = tk.Tk()
root.title("Employee Management System")
root.geometry("800x500")
root.minsize(650, 400)

# Form
form = ttk.LabelFrame(root, text="Employee Details", padding=10)
form.pack(fill="x", padx=10, pady=10)

ttk.Label(form, text="Employee Name:").grid(
    row=0, column=0, padx=5, pady=5, sticky="w"
)
entry_name = ttk.Entry(form, width=30)
entry_name.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(form, text="Salary:").grid(
    row=1, column=0, padx=5, pady=5, sticky="w"
)
entry_salary = ttk.Entry(form, width=30)
entry_salary.grid(row=1, column=1, padx=5, pady=5)

ttk.Label(form, text="Department:").grid(
    row=2, column=0, padx=5, pady=5, sticky="w"
)
entry_department = ttk.Entry(form, width=30)
entry_department.grid(row=2, column=1, padx=5, pady=5)

# Buttons
buttons = ttk.Frame(root)
buttons.pack(pady=5)

ttk.Button(
    buttons, text="Add Employee", command=add_employee
).grid(row=0, column=0, padx=5)

ttk.Button(
    buttons, text="Update Employee", command=update_employee
).grid(row=0, column=1, padx=5)

ttk.Button(
    buttons, text="Delete Employee", command=delete_employee
).grid(row=0, column=2, padx=5)

ttk.Button(
    buttons, text="Clear Fields", command=clear_fields
).grid(row=0, column=3, padx=5)

# Employee table
table_frame = ttk.LabelFrame(root, text="Employee Records", padding=10)
table_frame.pack(fill="both", expand=True, padx=10, pady=10)

columns = ("ID", "Name", "Salary", "Department")

employee_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for column in columns:
    employee_table.heading(column, text=column)
    employee_table.column(column, width=150)

employee_table.pack(fill="both", expand=True)

employee_table.bind("<<TreeviewSelect>>", select_employee)

root.mainloop()