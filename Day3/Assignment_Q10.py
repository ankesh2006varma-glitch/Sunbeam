
sub1 = int(input("Enter the marks in subject 1 : "))
sub2 = int(input("Enter the marks in subject 2 : "))
sub3 = int(input("Enter the marks in subject 3 : "))

total_marks = sub1+sub2+sub3 
avg = total_marks/3
print("Average marks of three subjects : ",avg)

if(avg>=90):
    print("Grade A")
elif(avg>=80 and avg<90):
    print("Grade B")
elif(avg>=70 and avg<80):
    print("Grade C")
elif(avg>=60 and avg<70):
    print("Grade D")
else:
    print("Grade F")