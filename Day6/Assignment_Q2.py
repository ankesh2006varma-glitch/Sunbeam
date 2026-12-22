# Create a dictionary containing product names and quantities. 
# Allow the user to purchase products. 
# Reduce the available quantity. 
# Display products that are out of stock. 

inventory = {
    "Laptop": 10,
    "Mobile": 15,
    "Headphone": 8,
    "Keyboard": 5,
    "Mouse": 0
}

def display_products():
    print("\n--- Product Inventory ---")
    for product, quantity in inventory.items():
        print(f"{product}: {quantity} available")

def purchase_product():
    product = input("\nEnter product name : ")

    if product in inventory:
        if inventory[product] > 0:
            quantity = int(input("Enter quantity to purchase : "))

            if quantity > 0 and quantity <= inventory[product]:
                inventory[product] -= quantity
                print(f"Successfully purchased {quantity} {product}(s)")
                print(f"Remaining stock : {inventory[product]}")
            elif quantity > inventory[product]:
                print("Insufficient stock available!")
            else:
                print("Please enter a valid quantity!")
        else:
            print("Product is out of stock!")
    else:
        print("Product not found!")

def display_out_of_stock():
    print("\n--- Out of Stock Products ---")

    found = False
    for product, quantity in inventory.items():
        if quantity == 0:
            print(product)
            found = True

    if not found:
        print("No products are out of stock.")

while True:
    print("\n===== PRODUCT INVENTORY SYSTEM =====")
    print("1. Display Products")
    print("2. Purchase Product")
    print("3. Display Out-of-Stock Products")
    print("4. Exit")

    choice = input("Enter your choice : ")

    if choice == "1":
        display_products()

    elif choice == "2":
        purchase_product()

    elif choice == "3":
        display_out_of_stock()

    elif choice == "4":
        print("Thanks for using the Inventory System !")
        break

    else:
        print("Invalid choice! Please try again.")
