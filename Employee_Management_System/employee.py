"""Employee classes: demonstrates classes, inheritance and polymorphism."""


class Employee:
    """Regular employee."""
    emp_type = "Regular"

    def __init__(self, emp_id, name, department, designation,
                 basic_salary, allowance, deductions):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.designation = designation
        self.basic_salary = basic_salary
        self.allowance = allowance
        self.deductions = deductions

    
    def calculate_net_salary(self):
        """Net = Basic + Allowance - Deductions"""
        return self.basic_salary + self.allowance - self.deductions

    def extra_pay(self):
        """Extra earnings (none for a regular employee)."""
        return 0.0

    def to_record(self):
        """Convert object to a pipe-separated line for the .txt file."""
        fields = [self.emp_type, self.emp_id, self.name, self.department,
                  self.designation, self.basic_salary, self.allowance,
                  self.deductions, self.extra_pay()]
        return "|".join(str(f) for f in fields)

    def details(self):
        return (f"ID          : {self.emp_id}\n"
                f"Name        : {self.name}\n"
                f"Type        : {self.emp_type}\n"
                f"Department  : {self.department}\n"
                f"Designation : {self.designation}\n"
                f"Basic Salary: {self.basic_salary:,.2f}\n"
                f"Allowance   : {self.allowance:,.2f}\n"
                f"Deductions  : {self.deductions:,.2f}")

    def __str__(self):
        return f"{self.emp_id} - {self.name} ({self.emp_type})"


class Manager(Employee):
    """Manager inherits Employee and adds a bonus (polymorphism)."""
    emp_type = "Manager"

    def __init__(self, emp_id, name, department, designation,
                 basic_salary, allowance, deductions, bonus=0.0):
        super().__init__(emp_id, name, department, designation,
                         basic_salary, allowance, deductions)
        self.bonus = bonus

    
    def extra_pay(self):
        return self.bonus

    def calculate_net_salary(self):
        return super().calculate_net_salary() + self.bonus

    def details(self):
        return super().details() + f"\nBonus       : {self.bonus:,.2f}"


def from_record(line):
    """Factory: rebuild an Employee/Manager object from a text-file line."""
    parts = line.strip().split("|")
    if len(parts) != 9:
        raise ValueError(f"Corrupt record: {line!r}")
    emp_type, emp_id, name, dept, desig, basic, allow, ded, bonus = parts
    args = (emp_id, name, dept, desig, float(basic), float(allow), float(ded))
    if emp_type == "Manager":
        return Manager(*args, bonus=float(bonus))
    return Employee(*args)
