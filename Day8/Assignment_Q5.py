# Create a class Student with name and marks. Add a method to display student details.

class Student():

    def __init__(self,name:str,marks:int):
        self.name = name
        self.marks = marks

    def student_details(self):
        print(f"Name : {self.name}")
        print(f"Marks : {self.marks}")

s1 = Student("Ankesh","85")

s1.student_details()