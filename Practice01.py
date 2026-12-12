
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print("Employee :", self.name)
        print("Salary :", self.salary)

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def display_info(self):
        print("Employee :", self.name)
        print("Salary :", self.salary)
        print("Department :", self.department)

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def display_info(self):
        print("Employee :", self.name)
        print("Salary :", self.salary)
        print("Programming Language :", self.programming_language)

# Greate objects
manager = Manager("Visal", 1500, "Data Science")
developer = Developer("Dara", 1200, "Python")

# Display infrmation
manager.display_info()

print()

developer.display_info()
