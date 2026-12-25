# Create a class Counter with a value starting at 0. Add methods to : increment decrement display value.

class Counter():

    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1
        print(f"After increment : {self.value}")

    def decrement(self):
        self.value -= 1
        print(f"After decrement : {self.value}")

    def display(self):
        print(f"Value : {self.value}")

counter = Counter()
counter.display() 

counter.increment()
counter.increment()
counter.display() 

counter.decrement()
counter.display()   