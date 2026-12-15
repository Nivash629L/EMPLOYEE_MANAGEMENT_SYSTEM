"""Custom exceptions used across the Employee Management System."""


class EmployeeError(Exception):
    """Base class for all application-specific errors."""


class EmployeeNotFoundError(EmployeeError):
    def __init__(self, emp_id):
        super().__init__(f"No employee found with ID '{emp_id}'.")


class DuplicateEmployeeError(EmployeeError):
    def __init__(self, emp_id):
        super().__init__(f"Employee ID '{emp_id}' already exists.")


class InvalidInputError(EmployeeError):
    """Raised when the user enters invalid data."""


class NegativeAmountError(InvalidInputError):
    """Raised when a salary amount is negative."""
    def __init__(self, amount):
        super().__init__(f"Amount cannot be negative (got {amount}).")


class DataFileError(EmployeeError):
    """Raised when the data file cannot be read or written."""
