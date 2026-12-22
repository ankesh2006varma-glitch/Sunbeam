# Create a set of fruits. Add three new fruits and remove two existing fruits.

fruits = {"apple", "banana", "orange", "mango", "grapes"}

print(f"Original set : {fruits}")

fruits.update({"kiwi", "pineapple", "watermelon"})

print(f"After adding three fruits : {fruits}")

fruits.remove("banana")
fruits.remove("orange")

print(f"Final set after removing two fruits : ")