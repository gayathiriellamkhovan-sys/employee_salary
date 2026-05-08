# employee.py

class Employee:
    def __init__(self, name, phone, email, position, basic_salary, allowance=0):
        self.name = name
        self.phone = phone
        self.email = email
        self.position = position
        self.basic_salary = basic_salary
        self.allowance = allowance

    def calculate_total_salary(self, bonus=0):
        total = self.basic_salary + self.allowance + bonus
        return total

    def get_details(self):
        return f"{self.position}: {self.name} | Basic: RM{self.basic_salary:.2f} | Allowance: RM{self.allowance:.2f}"

    def __str__(self):
        return f"Name: {self.name}, Phone: {self.phone}, Email: {self.email}, Position: {self.position}"

    def __add__(self, other):
        return self.calculate_total_salary() + other.calculate_total_salary()


class SeniorEmployee(Employee):
    def __init__(self, name, phone, email, position, basic_salary, allowance=0):
        super().__init__(name, phone, email, position, basic_salary, allowance)
        self.seniority_bonus = 500

    def calculate_total_salary(self, bonus=0):
        base_total = super().calculate_total_salary(bonus)
        return base_total + self.seniority_bonus

    def get_details(self):
        return f"{self.position} (Senior): {self.name} | Basic: RM{self.basic_salary:.2f} | Allowance: RM{self.allowance:.2f} | Seniority Bonus: RM{self.seniority_bonus:.2f}"

    def __str__(self):
        return f"Name: {self.name}, Phone: {self.phone}, Email: {self.email}, Position: {self.position} (Senior +RM500)"