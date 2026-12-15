# Employee Management System (Console-Based)

Run in VS Code terminal:  `python main.py`   (Python 3.8+, no external libraries)

## Folder Structure
```
Employee_Management_System/
├── main.py           # Menu loop, program entry point
├── operations.py     # Add / View / Search / Update / Delete / Salary functions
├── employee.py       # Employee and Manager classes (inheritance, polymorphism)
├── file_handler.py   # Reads/writes data/employees.txt
├── exceptions.py     # Custom exception classes
├── utils.py          # Input validation, formatting, lambda, map
├── data/
│   └── employees.txt # Data storage (pipe-separated text file)
├── screenshots/
│   └── sample_output.txt   # Sample console output (add your own screenshots here)
└── README.md
```

## Concepts Implemented (where to find them)
| Concept | Where used |
|---|---|
| if / elif / else | `main.py` menu handling, `operations.py` |
| Loops, range, enumerate | `main.py` `while True` menu; `file_handler.load_employees` (`enumerate`); `utils.line` uses string repetition |
| break / continue | `main.py` (exit menu, invalid choice); `utils.read_text`, `file_handler.load_employees` (skip blank lines) |
| assert | `operations.add_employee` (amounts must be >= 0) |
| User-defined functions, default args | `utils.line(char="-", length=78)` and all functions in `operations.py` |
| Scope (global / local) | `utils.operations_done` + `count_operation()` uses `global` |
| lambda | `utils.format_money`; sorting key in `print_table` |
| map | `utils.print_table` builds each row using `map(lambda ...)` |
| try / except / multiple exceptions | `main.py` (several except blocks), `utils.read_amount` (ValueError + NegativeAmountError) |
| Custom exceptions | `exceptions.py` (EmployeeNotFoundError, DuplicateEmployeeError, InvalidInputError, NegativeAmountError, DataFileError) |
| File handling & `with` | `file_handler.py` - mode `r` (load), `w` (save_all), `a` (append, ensure_file) |
| Classes & objects | `Employee` class with instance methods |
| Inheritance | `Manager(Employee)` uses `super().__init__` |
| Polymorphism | `Manager` overrides `calculate_net_salary()`, `extra_pay()`, `details()` |

## Net Salary Formula
- Regular: `Basic + Allowance - Deductions`
- Manager: `Basic + Allowance + Bonus - Deductions`

## Data File Format
`Type|ID|Name|Department|Designation|Basic|Allowance|Deductions|Bonus`
