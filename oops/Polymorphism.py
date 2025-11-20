'''Create a method make_sound() for classes Dog, Cat, and Cow.
All have the same method name but print different sounds.

class Dog:
    def __init__(self,name,breed,color):
        self.name=name
        self.breed=breed
        self.color=color

    def make_sound(self,sound):
        self.sound=sound
        

    def display_info(self):
        print(f"Your pet name is {self.name}")
        print(f"Your pet breed is {self.breed}")
        print(f"Your pet color is {self.color}")
        print(f"Your pet sound is {self.sound}")

class Cat(Dog):
    def __init__(self,name,breed,color):
        super().__init__(name,breed,color)
    
    def make_sound(self,sound):
        self.sound=sound
        
    
    def display_info(self):
        print(f"Your pet name is {self.name}")
        print(f"Your pet breed is {self.breed}")
        print(f"Your pet color is {self.color}")
        print(f"Your pet sound is {self.sound}")

class Cow(Dog):
    def __init__(self,name,breed,color):
        super().__init__(name,breed,color)
    
    def make_sound(self,sound):
        self.sound=sound

    def display_info(self):
        print(f"Your pet name is {self.name}")
        print(f"Your pet breed is {self.breed}")
        print(f"Your pet color is {self.color}")
        print(f"Your pet sound is {self.sound}")

print("-------------This is for Dog---------------")
d=Dog("tomy","Desi","black")
d.make_sound("Bhau Bhau")
d.display_info()
print("-------------This is for Cat---------------")
c=Cat("pusi","Brazil","white")
c.make_sound("meow meow")
c.display_info()
print("-------------This is for Cow---------------")
cow=Cow("guru","village","Brown")
cow.make_sound("hmmmmmaa hmmmmmaa")
cow.display_info()
        
# Another method
# Base Class
class Animal:
    def __init__(self, name, breed, color):
        self.name = name
        self.breed = breed
        self.color = color

    def make_sound(self, sound):
        self.sound = sound
        print(f"Your pet's sound is {self.sound}")

    def display_info(self):
        print(f"Pet Name  : {self.name}")
        print(f"Breed     : {self.breed}")
        print(f"Color     : {self.color}")
        print(f"Sound     : {self.sound}")


# Derived Classes
class Dog(Animal):
    def make_sound(self, sound="Bhau Bhau"):
        self.sound = sound
        print(f"Dog says: {self.sound}")


class Cat(Animal):
    def make_sound(self, sound="Meow Meow"):
        self.sound = sound
        print(f"Cat says: {self.sound}")


class Cow(Animal):
    def make_sound(self, sound="Hmmmmaa Hmmmmaa"):
        self.sound = sound
        print(f"Cow says: {self.sound}")


# ---------- Object Creation ----------
d = Dog("Tomy", "Desi", "Black")
d.make_sound()
d.display_info()

print("--------------")

c = Cat("Pusi", "Brazil", "White")
c.make_sound()
c.display_info()

print("--------------")

cow = Cow("Guru", "Village", "Brown")
cow.make_sound()
cow.display_info() '''

'''
Build a class hierarchy for Shape with subclasses Circle, Square, and Triangle. 
Each should have a calculate_area() method with different formulas.

import math

class Shape:
    def calculate_area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    
    def calculate_area(self):
        return math.pi * self.radius ** 2
    
class Square(Shape):
    def __init__(self,side):
        self.side=side

    def calculate_area(self):
        return self.side**2
    
class Triangle(Shape):
    def __init__(self,height,base):
        self.height=height
        self.base=base
    
    def calculate_area(self):
        return 0.5*self.base*self.height

circle=Circle(4)
print(f"Area of circle is {circle.calculate_area()}")
square=Square(4)
print(f"Area of square is {square.calculate_area()}")
triangle=Triangle(4,3)
print(f"Area of triangle is {triangle.calculate_area()}")
'''


'''Design a Payment base class with method process_payment().
Implement subclasses CreditCard, UPI, and NetBanking, each with different logic.'''

'''Write a program where print_details() behaves differently for Student, Teacher, and Principal.'''

'''Create a function operate_vehicle(vehicle) that can accept objects of Car, Bus, or Truck — all implement a drive() method differently.'''