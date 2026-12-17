
def student_result(name,marks):
    print("Student Name : ", name)

    if marks >= 40:
        print("Result : Passed")
    else:
        print("Result : Failed")

name = input("Enter student name : ")
marks = int(input("Enter marks : "))

student_result(name,marks)