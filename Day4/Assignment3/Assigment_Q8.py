# Write a function that takes marks as input and returns the grade.

def grade(marks):

    if(marks >= 90):
        return "A Grade"
    elif(marks >= 75):
        return "B Grade"
    elif(marks >= 50):
        return "C Grade"
    else:
        return "F Grade"

marks = int(input("Enter the marks : "))
res = grade(marks)
print(res)