# Write a function that takes a list and returns the largest element without using max()

def find_largest(numbers):

    largest = numbers[0]

    for num in numbers:
        if num > largest:
            largest = num

    return largest

numbers = [12, 20, 7, 52, 36, 45]

print(f"Largest element : {find_largest(numbers)}", )