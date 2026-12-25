# Create a class Student with name. Create a class Classroom that stores a list of students. Add a method to display all student names.

class Student():

    def __init__(self,name:str):
        self.name = name

    def display_student(self):
        print(f"List of students : {self.name}")

class Classroom:

    def __init__(self,classroom:str):
        self.classroom = classroom

    def display_classroom(self):

        for s in self.classroom:
            print(s.name)

s1 = Student("Ankesh")
s2 = Student("Vishal")
s3 = Student("Shreyash")
s4 = Student("Manthan")

students = [s1,s2,s3,s4]

c1 = Classroom(students)

c1.display_classroom()