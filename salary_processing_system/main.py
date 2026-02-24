class Employee:
    def __init__(self, emp_id, name, basic_salary, allowances, deductions):
        self.emp_id = emp_id
        self.name = name
        self.basic_salary = basic_salary
        self.allowances = allowances
        self.deductions = deductions

    def gross_salary(self):
        return self.basic_salary + self.allowances

    def net_salary(self):
        return self.gross_salary() - self.deductions

    def display(self):
        print(f"\nEmployee: {self.name} (ID: {self.emp_id})")
        print(f"  Basic Salary: ${self.basic_salary:,.2f}")
        print(f"  Allowances:   ${self.allowances:,.2f}")
        print(f"  Deductions:   ${self.deductions:,.2f}")
        print(f"  Gross Salary: ${self.gross_salary():,.2f}")
        print(f"  Net Salary:   ${self.net_salary():,.2f}")


class SalaryProcessor:
    def __init__(self):
        self.employees = {}

    def add_employee(self, emp_id, name, basic_salary, allowances=0, deductions=0):
        self.employees[emp_id] = Employee(emp_id, name, basic_salary, allowances, deductions)
        print(f"Employee {name} added!")

    def update_salary(self, emp_id):
        if emp_id in self.employees:
            emp = self.employees[emp_id]
            print(f"Updating salary for {emp.name}")
            try:
                emp.basic_salary = float(input("Enter new basic salary: "))
                emp.allowances = float(input("Enter new allowances: "))
                emp.deductions = float(input("Enter new deductions: "))
                print("Salary updated!")
            except ValueError:
                print("Invalid input!")
        else:
            print("Employee not found!")

    def process_monthly_salary(self, month):
        print(f"\n=== Salary Processing for {month} ===")
        total_payroll = 0
        for emp in self.employees.values():
            emp.display()
            total_payroll += emp.net_salary()
        print(f"\nTotal Payroll: ${total_payroll:,.2f}")

    def show_employee(self, emp_id):
        if emp_id in self.employees:
            self.employees[emp_id].display()
        else:
            print("Employee not found!")

    def show_all_employees(self):
        print(f"\n{'ID':<8} {'Name':<15} {'Basic':<12} {'Gross':<12} {'Net':<12}")
        print("-" * 65)
        for emp in self.employees.values():
            print(f"{emp.emp_id:<8} {emp.name:<15} ${emp.basic_salary:<11,.2f} ${emp.gross_salary():<11,.2f} ${emp.net_salary():<11,.2f}")

    def run(self):
        while True:
            print("\n=== Salary Processing System ===")
            print("1. Add Employee")
            print("2. Update Salary")
            print("3. View Employee")
            print("4. View All Employees")
            print("5. Process Monthly Salary")
            print("6. Exit")
            
            choice = input("Enter choice: ")
            
            if choice == '1':
                emp_id = input("Enter Employee ID: ")
                name = input("Enter Name: ")
                try:
                    basic = float(input("Enter Basic Salary: "))
                    allowances = float(input("Enter Allowances: "))
                    deductions = float(input("Enter Deductions: "))
                    self.add_employee(emp_id, name, basic, allowances, deductions)
                except ValueError:
                    print("Invalid input!")
            elif choice == '2':
                emp_id = input("Enter Employee ID: ")
                self.update_salary(emp_id)
            elif choice == '3':
                emp_id = input("Enter Employee ID: ")
                self.show_employee(emp_id)
            elif choice == '4':
                self.show_all_employees()
            elif choice == '5':
                month = input("Enter month (e.g., January 2026): ")
                self.process_monthly_salary(month)
            elif choice == '6':
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    processor = SalaryProcessor()
    processor.run()
