"""File handling: read (r), write (w) and append (a) using 'with'."""
import os
from employee import from_record
from exceptions import DataFileError

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "data", "employees.txt")


def ensure_file():
    """Create the data file if missing (append mode never erases data)."""
    try:
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        with open(DATA_FILE, "a"):
            pass
    except OSError as err:
        raise DataFileError(f"Cannot create data file: {err}")


def load_employees():
    """Read all employees from the file (mode 'r')."""
    employees = []
    try:
        with open(DATA_FILE, "r") as file:
            for line_no, line in enumerate(file, start=1):
                if not line.strip():
                    continue                      # skip blank lines
                try:
                    employees.append(from_record(line))
                except ValueError:
                    print(f"  [Warning] Skipping bad record on line {line_no}.")
    except FileNotFoundError:
        ensure_file()
    except PermissionError:
        raise DataFileError("Permission denied while reading the data file.")
    return employees


def save_all(employees):
    """Overwrite the file with the given list (mode 'w')."""
    try:
        with open(DATA_FILE, "w") as file:
            for emp in employees:
                file.write(emp.to_record() + "\n")
    except OSError as err:
        raise DataFileError(f"Could not write data file: {err}")


def append_employee(employee):
    """Add one record to the end of the file (mode 'a')."""
    try:
        with open(DATA_FILE, "a") as file:
            file.write(employee.to_record() + "\n")
    except OSError as err:
        raise DataFileError(f"Could not append to data file: {err}")
