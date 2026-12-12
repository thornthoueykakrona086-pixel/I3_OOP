
class Employee:
    def __init__(self, name, position, salary):
        self.__name = name
        self.__position = position
        self.__salary = 0
        self.set_salary(salary)

    # Getters
    def get_name(self):
        return self.__name

    def get_position(self):
        return self.__position

    def get_salary(self):
        return self.__salary

    # Setter with validation
    def set_salary(self, salary):
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        self.__salary = salary

    def display_info(self):
        print("Employee Name :", self.__name)
        print("Position :", self.__position)
        print("Salary :", self.__salary)

    def __str__(self):
        return (
            f"Employee Name : {self.__name}\n"
            f"Position : {self.__position}\n"
            f"Salary : {self.__salary}"
        )


# Create employees
e1 = Employee("Visal", "Lecturer", 800)
e2 = Employee("Dara", "Developer", 1000)
e3 = Employee("Lina", "Manager", 1500)

e1.display_info()
print()
e2.display_info()
print()
e3.display_info()

# Change salary
e1.set_salary(900)
print("\nNew Salary:", e1.get_salary())
