# Create a class Item with name and price. Create a class Cart that contains multiple items. Add a method to calculate total price.

class Item():

    def __init__(self,name:str,price:int):
        self.name = name
        self.price = price

class Cart:

    def __init__(self):
        self.items = []

    def add_item(self,item):
        self.items.append(item)

    def total_price(self):
        total = 0
        for i in self.items:
            total += i.price
        return total
    
    def display_cart(self):
        print("Cart details : ")
        for item in self.items:
            print("Item : ",item.name,"\nPrice : ",item.price)
        print(f"Total Price : {self.total_price()}")
    
s1 = Item("Laptop",50000)
s2 = Item("Mouse",500)
s3 = Item("Keyboard",1500)
s4 = Item("Headphone",2500)

cart = Cart()

cart.add_item(s1)
cart.add_item(s2)
cart.add_item(s3)
cart.add_item(s4)

cart.display_cart()