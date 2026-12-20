# Name: Abhinav Kumar | Roll No.: RU-25-10043 | Unit: 3 | Question: 3.2
"""Employee payroll using inheritance, overriding and polymorphism."""

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6} {self.name:<16} {self.department:<12} "
                f"₹{self.calculate_salary():>10.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Aarav", "IT", 30000, 6000, 3000, 2000),
    PartTimeEmployee("E102", "Riya", "Support", 500, 40),
    Intern("E103", "Kabir", "Design", 12000, 0.9),
]

print("ID     NAME             DEPARTMENT   MONTHLY SALARY")
print("-" * 55)
for employee in employees:
    print(employee.display_info())
print("-" * 55)
print(f"Total monthly expenditure: ₹{sum(e.calculate_salary() for e in employees):.2f}")
