# Create a dictionary containing a student's name, age, roll number, and marks.
# Display all the details. 
# Update the student's marks. 
# Add a new key called grade. 

student = {
    "Name": "Ankesh",
    "Age": 20,
    "Roll No.": 101196,
    "Marks": 85
}

print("Student Details : ")
for key, value in student.items():
    print(key, ":", value)

student["Marks"] = 92

student["Grade"] = "A"

print("\nUpdated Student Details : ")
for key, value in student.items():
    print(key, ":", value)