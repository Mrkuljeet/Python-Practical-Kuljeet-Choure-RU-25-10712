# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 3
# Question Number: 3.2 - University Employee & Payroll System

"""Demonstrates inheritance, method overriding, and polymorphism across
FullTimeEmployee, PartTimeEmployee, and Intern subclasses."""


class Employee:
    """Base university employee class."""

    def __init__(self, emp_id: str, name: str, department: str, base_salary: float) -> None:
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        """Compute monthly salary for a generic employee."""
        return round(self.base_salary, 2)

    def display_info(self) -> str:
        """Return formatted base employee information."""
        return (
            f"[{self.emp_id}] {self.name:<18} | Dept: {self.department:<16} | "
            f"Role: Generic      | Net Pay: Rs. {self.calculate_salary():>10.2f}"
        )


class FullTimeEmployee(Employee):
    """Regular salaried faculty/staff receiving HRA, DA, and performance bonus."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        base_salary: float,
        hra_pct: float = 0.20,
        da_pct: float = 0.15,
        bonus: float = 5000.0,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = float(bonus)

    def calculate_salary(self) -> float:
        """Calculate total salary = base + HRA + DA + bonus."""
        hra = self.base_salary * self.hra_pct
        da = self.base_salary * self.da_pct
        return round(self.base_salary + hra + da + self.bonus, 2)

    def display_info(self) -> str:
        """Override display_info with full-time allowance breakdown."""
        hra = self.base_salary * self.hra_pct
        da = self.base_salary * self.da_pct
        return (
            f"[{self.emp_id}] {self.name:<18} | Dept: {self.department:<16} | "
            f"Role: Full-Time    | Base: {self.base_salary:>8.2f} + HRA: {hra:>7.2f} "
            f"+ DA: {da:>7.2f} + Bonus: {self.bonus:>7.2f} | Net Pay: Rs. {self.calculate_salary():>10.2f}"
        )


class PartTimeEmployee(Employee):
    """Adjunct/visiting staff compensated strictly by hourly rate x hours worked."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        hourly_rate: float,
        hours_worked: float,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary=0.0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self) -> float:
        """Calculate pay as hourly_rate * hours_worked."""
        return round(self.hourly_rate * self.hours_worked, 2)

    def display_info(self) -> str:
        """Override display_info with hourly billing breakdown."""
        return (
            f"[{self.emp_id}] {self.name:<18} | Dept: {self.department:<16} | "
            f"Role: Part-Time    | Rate: Rs.{self.hourly_rate:>6.2f}/hr x {self.hours_worked:>5.1f} hrs "
            f"                     | Net Pay: Rs. {self.calculate_salary():>10.2f}"
        )


class Intern(Employee):
    """Student/research intern paid a fixed stipend scaled by attendance factor."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        stipend: float,
        attendance_factor: float,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary=stipend)
        self.attendance_factor = max(0.0, min(1.0, float(attendance_factor)))

    def calculate_salary(self) -> float:
        """Calculate stipend adjusted by attendance factor."""
        return round(self.base_salary * self.attendance_factor, 2)

    def display_info(self) -> str:
        """Override display_info with stipend and attendance breakdown."""
        return (
            f"[{self.emp_id}] {self.name:<18} | Dept: {self.department:<16} | "
            f"Role: Intern       | Stipend: {self.base_salary:>8.2f} x Att: {self.attendance_factor * 100:>5.1f}% "
            f"                      | Net Pay: Rs. {self.calculate_salary():>10.2f}"
        )


def generate_payroll_report(employees: list[Employee]) -> None:
    """Polymorphically compute and print monthly university payroll report."""
    print("=" * 116)
    print("                     UNIVERSITY EMPLOYEE & MONTHLY PAYROLL REPORT")
    print("=" * 116)

    total_expenditure = 0.0
    role_totals: dict[str, float] = {}

    for emp in employees:
        # Polymorphic dispatch on display_info() and calculate_salary()
        print(emp.display_info())
        salary = emp.calculate_salary()
        total_expenditure += salary
        role_name = type(emp).__name__
        role_totals[role_name] = role_totals.get(role_name, 0.0) + salary

    print("=" * 116)
    print("Category-Wise Expenditure Summary:")
    for role, subtotal in role_totals.items():
        print(f"  - {role:<18}: Rs. {subtotal:>12.2f}")
    print("-" * 116)
    print(f"Total Employees          : {len(employees)}")
    print(f"Total Monthly Expenditure: Rs. {total_expenditure:>12.2f}")
    print("=" * 116)


def main() -> None:
    """Create mixed Employee subclass instances and generate payroll report."""
    roster: list[Employee] = [
        FullTimeEmployee("FT101", "Dr. Ananya Sharma", "Computer Science", 75000.0, 0.20, 0.15, 8000.0),
        FullTimeEmployee("FT102", "Prof. Rajesh Nair", "Mathematics", 68000.0, 0.20, 0.15, 6000.0),
        PartTimeEmployee("PT201", "Meera Kulkarni", "Data Science", 1200.0, 42.5),
        PartTimeEmployee("PT202", "Vikram Joshi", "Physics", 950.0, 36.0),
        Intern("IN301", "Kuljeet Choure", "AI Lab", 18000.0, 0.95),
        Intern("IN302", "Sneha Patel", "Robotics Lab", 16000.0, 0.88),
    ]
    generate_payroll_report(roster)


if __name__ == "__main__":
    main()
