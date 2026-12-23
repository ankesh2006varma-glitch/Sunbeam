# Given a list of prices, use map() to apply a 10% discount to each price.

def discount():

    prices = [100,200,300,400,500,600,700,800,900]
    discount = lambda n : n *0.90
    dis_price = list(map(discount,prices))

    print(f"Original price : {prices}")
    print(f"Price after discount : {dis_price}")

discount()