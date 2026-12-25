# Create a class Product with name and price. Create a class Order that contains multiple products.
# Add a method to calculate the total order amount.

class Product():

    def __init__(self,name:str,price:int):
        self.name = name
        self.price = price

class Order:

    def __init__(self):
        self.orders = []

    def add_item(self,item):
        self.orders.append(item)

    def total_price(self):
        total = 0
        for i in self.orders:
            total += i.price
        return total
    
    def display_order(self):
        print("Order details : ")
        for item in self.orders:
            print("Product : ",item.name,"\nPrice : ",item.price)
        print(f"Total Price : {self.total_price()}")
    
s1 = Product("Paneer",600)
s2 = Product("Shrikhhand",500)
s3 = Product("Basundi",1000)

order = Order()

order.add_item(s1)
order.add_item(s2)
order.add_item(s3)

order.display_order()