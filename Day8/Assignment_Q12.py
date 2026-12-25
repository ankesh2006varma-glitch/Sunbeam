# Create a class Author with name. Create a class Book that has an Author object. Display book and author details.

class Author:
    def __init__(self, name):
        self.name = name

    def display_author(self):
        print("Author Name : ", self.name)

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display_book(self):
        print("Book Title : ", self.title)
        self.author.display_author()

a1 = Author("Stan Lee")

b1 = Book("Marvel", a1)

b1.display_book()