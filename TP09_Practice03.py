
class Student:

    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name


class Teacher:

    def __init__(self, teacher_id, name):
        self.teacher_id = teacher_id
        self.name = name


class Course:

    def __init__(self, course_name, course_code):
        self.course_name = course_name
        self.course_code = course_code
        self.teacher = None
        self.students = []

    def assign_teacher(self, teacher):
        self.teacher = teacher

    def enroll_student(self, student):
        self.students.append(student)

    def show_course_information(self):

        print("Course:", self.course_name)
        print("Course Code:", self.course_code)

        if self.teacher:
            print("Teacher:", self.teacher.name)

        print("Students:")

        for student in self.students:
            print(student.student_id, student.name)


class University:

    def __init__(self, name):
        self.name = name
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)

    def show_courses(self):
        print("University:", self.name)

        for course in self.courses:
            print(course.course_name)


# Create students
s1 = Student("S001", "Dara")
s2 = Student("S002", "Sokha")

# Create teacher
t1 = Teacher("T001", "Visal")

# Create course
course = Course(
    "Object-Oriented Programming",
    "OOP101"
)

# Assign teacher
course.assign_teacher(t1)

# Enroll students
course.enroll_student(s1)
course.enroll_student(s2)

# Create university
university = University("ITC")

# Add course
university.add_course(course)

# Display information
university.show_courses()

print("--------------------")

course.show_course_information()
