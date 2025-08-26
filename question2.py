# Base class
class Animal:
    def move(self):
        print("Animal is moving")


# Inherits move() without changes from base class
class Dog(Animal):
    pass


# Overrides move() 
class Bird(Animal):
    def move(self):
        print("Flying")


# Overrides move()
class Fish(Animal):
    def move(self):
        print("Swimming")


# Call objects
a1 = Dog()
a2 = Bird()
a3 = Fish()

# Call method 
a1.move()   # Inherited from Animal
a2.move()   # Bird's version
a3.move()   # Fish's version
