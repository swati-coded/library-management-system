print("Welcome to the Library Management System.")
print("Greetings, Admin!")

class Book:
    def __init__(self,name,author,genre,quantity):
        self.name = name
        self.author = author
        self.genre = genre
        self.quantity=quantity

    def show_book(self):
        print("Book Details:\n")
        print("Name: ", self.name)
        print("Author: ", self.author)
        print("Genre: ", self.genre)
        print("Quantity: ", self.quantity)

    def update_quantity(self, ch, quantity):
        if ch.upper() == "A":
            self.quantity += quantity

        elif ch.upper() == "R":
            if quantity > self.quantity:
                print("Not enough books available.")
            else:
                self.quantity -= quantity


        
    
name = input("Enter book name: ")
author = input("Enter book author: ")
genre = input("Enter book genre: ")
quantity = int(input("Enter book quantity: "))

change = int(input("Enter quantity to add/remove: "))
ch = input("Add or Remove: ")


b1 =Book(name,author,genre,quantity)
b1.show_book()
b1.update_quantity(ch,change)
b1.show_book()


        