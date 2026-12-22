# Create a set of even numbers from 1 to 20 using a loop. 

even_numbers = set()

for i in range(1, 21):
    if i % 2 == 0:
        even_numbers.add(i)

print(f"Set of even numbers : {even_numbers}")