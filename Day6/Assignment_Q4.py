#Create two sets representing students attending classes on Monday and Tuesday. 
#Find students who attended both days. 
# Find students who attended only Monday. 
# Find students who attended only Tuesday. 

monday = {"Rahul", "Rehan", "Vishal", "Shreyash", "Ankesh"}
tuesday = {"Shlok", "Sarthak", "Akhilesh", "Manthan", "Ankesh"}

# Students who attended both days
both_days = monday.intersection(tuesday)

# Students who attended only Monday
only_monday = monday.difference(tuesday)

# Students who attended only Tuesday
only_tuesday = tuesday.difference(monday)

# Display the results
print(f"Students who attended both days : {both_days}")
print(f"Students who attended only Monday : {only_monday}")
print(f"Students who attended only Tuesday : {only_tuesday}")