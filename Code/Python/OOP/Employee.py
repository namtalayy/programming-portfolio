class Employee:
    def __init__(self, emp_id, emp_name, emp_salary, emp_department):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.emp_salary = emp_salary
        self.emp_department = emp_department
        
    def calculate_emp_salary(self, hours):
        if hours > 50:
            ot = hours - 50
            self.emp_salary = self.emp_salary + (ot * (self.emp_salary / 50))
            
    def emp_assign_department(self, department):
        self.emp_department = department

    def employee_details(self):
        print(f"Employee ID: {self.emp_id}")
        print(f"Employee Name: {self.emp_name}")
        print(f"Employee Salary: {self.emp_salary:.2f}")
        print(f"Employee Department: {self.emp_department}\n")

emp1 = Employee(204, "Mani", 20000, "IT")
emp2 = Employee(404, "Mark", 30000, "HR")

emp1.calculate_emp_salary(60)
emp2.calculate_emp_salary(70)

emp1.employee_details()
emp2.employee_details()