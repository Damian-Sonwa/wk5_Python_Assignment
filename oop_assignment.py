# QUESTION 1

# Parent class (blueprint)
class Book:
    def __init__(self, title, author):
        self.title = title   # attribute
        self.author = author

    def describe(self):  # method
        print(f"'{self.title}' by {self.author}")


# A Subclass (inherits from Book)
class Novel(Book):
    def describe(self):  
        print(f"Novel: '{self.title}' written by {self.author}")


# Another subclass
class Textbook(Book):
    def describe(self):  
        print(f"Textbook: '{self.title}' by {self.author}, used for study")


# Create objects
book1 = Novel("Purple Hibiscus", "Chimamanda N. Adichie")
book2 = Textbook("Physics 101", "Dr. Smith")

# Call methods
book1.describe()
book2.describe()
