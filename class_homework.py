import utils.session
class Student:
    def __init__(self,r,n,g):
        self.roll = r
        self.name = n
        self.grade = g
    def student_info(self):
        print(f"I am {self.name}, my roll and grade is {self.roll} and {self.grade}.")

T = Student(10,'Jonayet',3.5)
S = Student(20,'Mahim',3.6)
J = Student(30,'Ariif',3.4)
T.student_info()
S.student_info()
J.student_info()
