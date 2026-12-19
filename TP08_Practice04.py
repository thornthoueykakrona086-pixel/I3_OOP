
class Student:

    def __init__(self, name, student_id, grades):
        self.name = name
        self.student_id = student_id
        self.grades = grades

    def __str__(self):
        return (
            f"Name: {self.name}, "
            f"ID: {self.student_id}, "
            f"Grades: {self.grades}"
        )

    def __len__(self):
        return len(self.grades)

    def __repr__(self):
        return (
            f"Student({self.name!r}, "
            f"{self.student_id!r}, "
            f"{self.grades!r})"
        )

    def average(self):
        if len(self.grades) == 0:
            return 0

        return sum(self.grades) / len(self.grades)


# Create object
student = Student(
    "Dara",
    "S001",
    [80, 90, 85, 95]
)

# Display information
print(student)

# Number of grades
print("Number of grades:", len(student))

# Average
print("Average:", student.average())

# Object representation
print(repr(student))
