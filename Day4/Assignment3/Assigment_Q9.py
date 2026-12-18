# Write a function that takes age as input and returns whether the person is eligible to vote.

def voting(age):
    
    if(age>=18):
        return "Eligible to vote"
    else:
        return "Not eligible to vote"

age = int(input("Enter the age : "))
res = voting(age)
print(res)