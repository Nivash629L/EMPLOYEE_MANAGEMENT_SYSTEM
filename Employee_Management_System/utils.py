"""Helper functions: validation, formatting, lambda and map."""
from exceptions import InvalidInputError, NegativeAmountError


operations_done = 0

format_money = lambda amount: f"{amount:,.2f}"        


def count_operation():
    """Uses the 'global' keyword to modify a global variable."""
    global operations_done
    operations_done += 1


def line(char="-", length=78):
    """Function with default arguments."""
    return char * length


def read_text(prompt, allow_empty=False):
    """Keep asking until valid text is entered."""
    while True:
        value = input(prompt).strip()
        if not value and not allow_empty:
            print("  Input cannot be empty. Try again.")
            continue                                  
        return value


def read_amount(prompt, allow_empty=False):
    """Read a non-negative number. Returns None if empty is allowed."""
    while True:
        text = input(prompt).strip()
        if not text and allow_empty:
            return None
        try:
            amount = float(text)
            if amount < 0:
                raise NegativeAmountError(amount)
            return amount
        except NegativeAmountError as err:            
            print(f"  {err}")
        except ValueError:                            
            print("  Please enter a valid number.")


def read_choice(prompt, valid):
    while True:
        choice = input(prompt).strip()
        if choice in valid:
            return choice
        print(f"  Invalid choice. Options: {', '.join(valid)}")


def validate_id(emp_id):
    if not emp_id.isalnum():
        raise InvalidInputError("Employee ID must contain only letters and digits.")
    return emp_id.upper()


def print_table(employees):
    """Print employees as a table (uses sorted + lambda + map)."""
    ordered = sorted(employees, key=lambda e: e.emp_id)   
    print(line("="))
    print(f"{'ID':<8}{'Name':<20}{'Department':<14}{'Designation':<18}"
          f"{'Type':<9}{'Net Salary':>10}")
    print(line("="))
    rows = map(lambda e: f"{e.emp_id:<8}{e.name[:18]:<20}{e.department[:12]:<14}"
                         f"{e.designation[:16]:<18}{e.emp_type:<9}"
                         f"{format_money(e.calculate_net_salary()):>10}",
               ordered)                                   
    for row in rows:
        print(row)
    print(line("="))
    print(f"Total employees: {len(ordered)}")
