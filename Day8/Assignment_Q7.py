# Create a class BankAccount with : account number balance. Add methods to deposit and withdraw money.

class BankAccount():

    def __init__(self,acc_num:int,bal:float):
        self.acc_number = acc_num
        self.balance = bal
    
    def deposit(self,amount):
        self.balance += amount
        print(f"Deposited : {amount}")

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn : {amount}")
        else:
            print("Insufficient balance")

    def display(self):
        print("Account Number:", self.acc_number)
        print("Balance:", self.balance)

a1 = BankAccount(101196,50000)

a1.display()

a1.deposit(10000)
a1.withdraw(20000)

a1.display()