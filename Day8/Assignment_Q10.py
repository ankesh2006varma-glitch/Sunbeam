# Create a class Book with title and author. Add a method to display book details.

class Book():

    def __init__(self,title:str,author:str):
        self.title = title
        self.author = author

    def book_details(self):
        print(f"Book title : {self.title}")
        print(f"Book author : {self.author}")

b1 = Book("Marvel","Stan Lee")

b1.book_details()