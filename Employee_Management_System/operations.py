"""All menu operations (CRUD + salary calculation)."""
import file_handler
from employee import Employee, Manager
from exceptions import (EmployeeNotFoundError, DuplicateEmployeeError)
from utils import (read_text, read_amount, read_choice, validate_id,
                   print_table, format_money, count_operation, line)


def find_employee(employees, emp_id):
    """Linear search; raises a custom exception when not found."""
    for emp in employees:
        if emp.emp_id == emp_id:
            return emp
    raise EmployeeNotFoundError(emp_id)


def add_employee():
    employees = file_handler.load_employees()
    emp_id = validate_id(read_text("Enter Employee ID: "))
    if any(e.emp_id == emp_id for e in employees):
        raise DuplicateEmployeeError(emp_id)

    name = read_text("Enter Name: ")
    department = read_text("Enter Department: ")
    designation = read_text("Enter Designation: ")
    basic = read_amount("Enter Basic Salary: ")
    allowance = read_amount("Enter Allowance: ")
    deductions = read_amount("Enter Deductions: ")
    kind = read_choice("Type - 1.Regular  2.Manager : ", ("1", "2"))

    assert basic >= 0 and allowance >= 0 and deductions >= 0, "Amounts must be >= 0"

    if kind == "2":
        bonus = read_amount("Enter Manager Bonus: ")
        employee = Manager(emp_id, name, department, designation,
                           basic, allowance, deductions, bonus)
    else:
        employee = Employee(emp_id, name, department, designation,
                            basic, allowance, deductions)

    file_handler.append_employee(employee)
    count_operation()
    print(f"\n  Employee {emp_id} added successfully.")


def view_all_employees():
    employees = file_handler.load_employees()
    if not employees:
        print("\n  No employee records found.")
        return
    print_table(employees)
    count_operation()


def search_employee():
    employees = file_handler.load_employees()
    emp_id = validate_id(read_text("Enter Employee ID to search: "))
    emp = find_employee(employees, emp_id)
    print("\n" + line())
    print(emp.details())                      
    print(line())
    count_operation()


def update_employee():
    employees = file_handler.load_employees()
    emp_id = validate_id(read_text("Enter Employee ID to update: "))
    emp = find_employee(employees, emp_id)
    print("\nCurrent details:\n" + emp.details())
    print("\n(Press Enter to keep the current value)")

    emp.name = read_text(f"Name [{emp.name}]: ", True) or emp.name
    emp.department = read_text(f"Department [{emp.department}]: ", True) or emp.department
    emp.designation = read_text(f"Designation [{emp.designation}]: ", True) or emp.designation

    for field, label in (("basic_salary", "Basic Salary"),
                         ("allowance", "Allowance"),
                         ("deductions", "Deductions")):
        new = read_amount(f"{label} [{getattr(emp, field)}]: ", True)
        if new is not None:
            setattr(emp, field, new)

    if isinstance(emp, Manager):
        new = read_amount(f"Bonus [{emp.bonus}]: ", True)
        if new is not None:
            emp.bonus = new

    file_handler.save_all(employees)
    count_operation()
    print(f"\n  Employee {emp_id} updated successfully.")


def delete_employee():
    employees = file_handler.load_employees()
    emp_id = validate_id(read_text("Enter Employee ID to delete: "))
    emp = find_employee(employees, emp_id)
    confirm = read_choice(f"Delete {emp.name}? (y/n): ", ("y", "n", "Y", "N"))
    if confirm.lower() == "n":
        print("  Deletion cancelled.")
        return
    employees.remove(emp)
    file_handler.save_all(employees)
    count_operation()
    print(f"\n  Employee {emp_id} deleted successfully.")


def calculate_salary():
    employees = file_handler.load_employees()
    emp_id = validate_id(read_text("Enter Employee ID: "))
    emp = find_employee(employees, emp_id)

    print("\n" + line())
    print(f"  Salary Slip - {emp.name} ({emp.emp_id})")
    print(line())
    print(f"  Basic Salary : {format_money(emp.basic_salary):>12}")
    print(f"  Allowance    : {format_money(emp.allowance):>12}")
    if emp.extra_pay():
        print(f"  Bonus        : {format_money(emp.extra_pay()):>12}")
    print(f"  Deductions   : {format_money(emp.deductions):>12}")
    print(line("."))
    print(f"  NET SALARY   : {format_money(emp.calculate_net_salary()):>12}")
    print(line())
    count_operation()
