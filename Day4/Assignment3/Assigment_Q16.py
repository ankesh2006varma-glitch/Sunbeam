# Write a function that takes a list of list and returns the sum of all even list.

def sum_even(list):
    total = 0

    for num in list:
        if num % 2 == 0:
            total += num

    return total

list = [1, 2, 3, 4, 5, 6, 7, 8]

print(f"Sum of even list : {sum_even(list)}")