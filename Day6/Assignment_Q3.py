# Store student names and their marks in a dictionary. 
# Add new students. 
# Search for a student. 
# Update marks. 
# Delete a student. 
# Display the topper. 

student = {
    "Rahul" : 45,
    "Manthan" : 60,
    "Rehan" : 50
}

print("Student Details : ")
for key, value in student.items():
    print(key, ":", value)

def add_new_students():
    student["Ankesh"] = 85
    student["Shreyash"] = 80
    print("\nNew students added successfully!")

def search_student():
    name = input("\nEnter student name to search : ")
    if name in student:
        print(name, ":", student[name])
    else:
        print("Student not found!")     
     
def update_marks():

    name = input("\nEnter student name to update marks : ")
    
    if name in student:
        marks = int(input("Enter new marks : "))
        student[name] = marks
        print("Marks updated successfully!")
    else:
        print("Student not found!")

def delete_student():
    name = input("\nEnter student name to delete : ")
    
    if name in student:
        del student[name]
        print("Student deleted successfully!")
    else:
        print("Student not found!")

def display_topper():
    if student:
        topper = max(student, key=student.get)
        print("\nClass Topper : ")
        print(topper, ":", student[topper])
    else:
        print("No student records available!")

add_new_students()
search_student()
update_marks()
delete_student()
display_topper()

print("\nUpdated Student Details : ")
for key, value in student.items():
    print(key, ":", value)