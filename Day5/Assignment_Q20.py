# Write a program to find the second largest element in a numbers.

numbers = [10, 20, 40, 30, 50]

numbers = list(set(numbers))
numbers.sort()

if len(numbers) >= 2:
    print("Second largest element is : ", numbers[-2])
else:
    print("Second largest element does not exist.")