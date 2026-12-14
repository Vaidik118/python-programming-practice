# 19_mini_projects/06_oop_employee_manager.py


class Employee:
    def __init__(self, employee_id, name, department, salary):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):
        print(
            f"{self.employee_id:<8}"
            f"{self.name:<20}"
            f"{self.department:<20}"
            f"₹{self.salary:,.2f}"
        )

    def update_salary(self, new_salary):
        if new_salary <= 0:
            raise ValueError("Salary must be greater than zero.")

        self.salary = new_salary


class EmployeeManager:
    def __init__(self):
        self.employees = {}
        self.next_id = 1

    def add_employee(self, name, department, salary):
        name = name.strip()
        department = department.strip()

        if not name or not department:
            print("Name and department cannot be empty.")
            return

        if salary <= 0:
            print("Salary must be greater than zero.")
            return

        employee = Employee(
            self.next_id,
            name,
            department,
            salary
        )

        self.employees[self.next_id] = employee

        print(f"Employee added successfully! ID: {self.next_id}")
        self.next_id += 1

    def view_employees(self):
        if not self.employees:
            print("No employees found.")
            return

        print("\n" + "-" * 68)
        print(
            f"{'ID':<8}"
            f"{'Name':<20}"
            f"{'Department':<20}"
            f"{'Salary':<15}"
        )
        print("-" * 68)

        for employee in self.employees.values():
            employee.display()

        print("-" * 68)

    def search_employee(self, employee_id):
        employee = self.employees.get(employee_id)

        if employee:
            print("\nEmployee found:")
            print("-" * 68)
            print(
                f"{'ID':<8}"
                f"{'Name':<20}"
                f"{'Department':<20}"
                f"{'Salary':<15}"
            )
            employee.display()
        else:
            print("Employee not found.")

    def update_employee(self, employee_id):
        employee = self.employees.get(employee_id)

        if not employee:
            print("Employee not found.")
            return

        print("1. Update name")
        print("2. Update department")
        print("3. Update salary")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Enter new name: ").strip()

            if name:
                employee.name = name
                print("Name updated successfully.")
            else:
                print("Name cannot be empty.")

        elif choice == "2":
            department = input("Enter new department: ").strip()

            if department:
                employee.department = department
                print("Department updated successfully.")
            else:
                print("Department cannot be empty.")

        elif choice == "3":
            try:
                salary = float(input("Enter new salary: "))
                employee.update_salary(salary)
                print("Salary updated successfully.")

            except ValueError as error:
                print(f"Invalid salary: {error}")

        else:
            print("Invalid choice.")

    def delete_employee(self, employee_id):
        employee = self.employees.pop(employee_id, None)

        if employee:
            print(f"Employee '{employee.name}' deleted successfully.")
        else:
            print("Employee not found.")

    def total_salary(self):
        total = sum(
            employee.salary
            for employee in self.employees.values()
        )

        print(f"Total employee salary: ₹{total:,.2f}")


def get_employee_id():
    try:
        employee_id = int(input("Enter employee ID: "))

        if employee_id <= 0:
            print("Employee ID must be positive.")
            return None

        return employee_id

    except ValueError:
        print("Enter a valid employee ID.")
        return None


def main():
    manager = EmployeeManager()

    while True:
        print("\n" + "=" * 40)
        print("       EMPLOYEE MANAGEMENT SYSTEM")
        print("=" * 40)
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Calculate Total Salary")
        print("7. Exit")
        print("=" * 40)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            name = input("Enter employee name: ")
            department = input("Enter department: ")

            try:
                salary = float(input("Enter salary: "))
                manager.add_employee(name, department, salary)
            except ValueError:
                print("Enter a valid salary.")

        elif choice == "2":
            manager.view_employees()

        elif choice == "3":
            employee_id = get_employee_id()

            if employee_id is not None:
                manager.search_employee(employee_id)

        elif choice == "4":
            employee_id = get_employee_id()

            if employee_id is not None:
                manager.update_employee(employee_id)

        elif choice == "5":
            employee_id = get_employee_id()

            if employee_id is not None:
                manager.delete_employee(employee_id)

        elif choice == "6":
            manager.total_salary()

        elif choice == "7":
            print("Thank you for using Employee Management System!")
            break

        else:
            print("Invalid choice! Select from 1 to 7.")


if __name__ == "__main__":
    main()