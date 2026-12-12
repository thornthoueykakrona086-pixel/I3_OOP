
# Parent class 1
class TheoryCourse:
    def study_theory(self):
        print("Studying mathematical theory.")


# Parent class 2
class PracticalCourse:
    def do_practice(self):
        print("Performing practical programming.")


# Child class inherits from both parents
class DataScienceCourse(TheoryCourse, PracticalCourse):
    def course_info(self):
        print("Course : Data Science")


course = DataScienceCourse()

course.study_theory()
course.do_practice()
course.course_info()
