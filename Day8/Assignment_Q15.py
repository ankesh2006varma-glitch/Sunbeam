# Create a class Teacher with name. Create a class Course that is associated with a Teacher. Display course and teacher details.

class Teacher():

    def __init__(self,name:str,degree:str):
        self.name = name
        self.degree = degree

    def display_teacher(self):
        print(f"Name : {self.name}")
        print(f"Degree : {self.degree}")


class Course:

    def __init__(self,course_name:str,teacher):
        self.course_name = course_name
        self.teacher = teacher

    def display_course(self):

        print("Course Details : ")
        print("Course name : ",self.course_name)


        print("\nTeacher Details : ")
        self.teacher.display_teacher()

t1 = Teacher("Nisha","DAC")

m1 = Course("Python",t1)

m1.display_course()