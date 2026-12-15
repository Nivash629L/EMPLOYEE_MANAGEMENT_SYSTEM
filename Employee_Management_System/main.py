"""Employee Management System - entry point (run:  python main.py)"""
import file_handler
import operations
import utils
from exceptions import EmployeeError

MENU = """
{bar}
        EMPLOYEE MANAGEMENT SYSTEM
{bar}
  1. Add New Employee
  2. View All Employees
  3. Search Employee by ID
  4. Update Employee Details
  5. Delete Employee
  6. Calculate Net Salary
  7. Exit
{bar}"""


ACTIONS = {
    "1": operations.add_employee,
    "2": operations.view_all_employees,
    "3": operations.search_employee,
    "4": operations.update_employee,
    "5": operations.delete_employee,
    "6": operations.calculate_salary,
}


def main():
    try:
        file_handler.ensure_file()
    except EmployeeError as err:
        print(f"Startup error: {err}")
        return

    while True:
        print(MENU.format(bar=utils.line("=", 40)))
        try:
            choice = input("Enter your choice (1-7): ").strip()
            if choice == "7":
                print(f"\nOperations completed this session: {utils.operations_done}")
                print("Thank you for using the Employee Management System. Goodbye!")
                break
            action = ACTIONS.get(choice)
            if action is None:
                print("  Invalid choice. Please enter a number from 1 to 7.")
                continue
            action()
        except EmployeeError as err:          
            print(f"\n  Error: {err}")
        except AssertionError as err:
            print(f"\n  Validation failed: {err}")
        except (EOFError, KeyboardInterrupt):  
            print("\n\nInput interrupted. Exiting program.")
            break
        except Exception as err:               
            print(f"\n  Unexpected error: {err}")
        finally:
            pass


if __name__ == "__main__":
    main()
