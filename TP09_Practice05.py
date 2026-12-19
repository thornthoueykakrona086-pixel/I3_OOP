
class Employee:

    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary


class Department:

    def __init__(self, department_name):
        self.department_name = department_name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)
        print(employee.name, "added")

    def remove_employee(self, employee_id):

        for employee in self.employees:

            if employee.employee_id == employee_id:
                self.employees.remove(employee)
                print("Employee removed")
                return

        print("Employee not found")

    def calculate_total_salary(self):
        return sum(
            employee.salary for employee in self.employees
        )

    def find_employee(self, employee_id):

        for employee in self.employees:

            if employee.employee_id == employee_id:
                return employee

        return None


class Company:

    def __init__(self, name):
        self.name = name
        self.departments = []

    def add_department(self, department):
        self.departments.append(department)

    def show_departments(self):

        print("Company:", self.name)

        for department in self.departments:
            print(department.department_name)


# Create employees
e1 = Employee("E001", "Dara", 500)
e2 = Employee("E002", "Sokha", 600)
e3 = Employee("E003", "Visal", 700)

# Create department
department = Department("IT")

# Add employees
department.add_employee(e1)
department.add_employee(e2)
department.add_employee(e3)

# Calculate salary
print(
    "Total Salary:",
    department.calculate_total_salary()
)

# Find employee
result = department.find_employee("E002")

if result:
    print("Found:", result.name)
else:
    print("Employee not found")

# Create company
company = Company("ABC Company")

company.add_department(department)

company.show_departments()

# Remove employee
department.remove_employee("E001")

print(
    "New Total Salary:",
    department.calculate_total_salary()
)
