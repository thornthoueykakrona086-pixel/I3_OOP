
class Course:
    def __init__(self, course_name, course_code):
        self.__course_name = course_name
        self.__course_code = course_code
        self.__students = []

    def add_student(self, name):
        if not name:
            raise ValueError("Student name cannot be empty")

        if name in self.__students:
            print(name, "is already registered")
        else:
            self.__students.append(name)

    def remove_student(self, name):
        if name in self.__students:
            self.__students.remove(name)
        else:
            print(name, "was not found")

    def display_students(self):
        print("Course :", self.__course_name)
        print("Course Code :", self.__course_code)
        print("\nRegistered Students :")

        for i, student in enumerate(self.__students, start=1):
            print(f"{i}. {student}")

    def student_count(self):
        return len(self.__students)


course = Course("Advanced Programming", "APDS-06")

course.add_student("Visal")
course.add_student("Dara")
course.add_student("Sna")
course.add_student("Lina")
course.add_student("Vanna")

# Test duplicate registration
course.add_student("Visal")

course.display_students()

print("\nTotal Students :", course.student_count())
