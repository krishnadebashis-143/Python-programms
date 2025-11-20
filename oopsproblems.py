# class Student:
#     def __init__(self,name,marks1,marks2,marks3):
#         self.name=name
#         self.__marks1=marks1
#         self.__marks2=marks2
#         self.__marks3=marks3
    
#     def get_marks(self):
#         return self.__marks1,self.__marks2,self.__marks3
    
#     def total_marks(self):
#         total=self.__marks1+self.__marks2+self.__marks3
#         return total
    
#     def avg_marks(self):
#         avg=self.total_marks()/3
#         return avg
    
#     def grade(self):
#         if self.total_marks()>90:
#             print(f"{self.name } grade is A")
#         elif self.total_marks()<75:
#             print(f"{self.name} and grade is B")
#         else:
#             print(f"{self.name} is fail")

# s=Student("Krishna",20,30,40)
# s.avg_marks()
# s.total_marks()
# s.grade()


# class BankAccount:
#     def __init__(self,account_holder,account_number,balance):
#         self.account_holder=account_holder
#         self.account_number=account_number
#         self.__balance=balance

#     def deposit(self,amount):
#         if amount>0:
#             self.__balance += amount
    
#     def withdraw(self,amount):
#         if amount>0:
#             self.__balance -= amount

#     def display_balance(self):
#         print(f"At the last available balance is {self.__balance}")

# user=BankAccount("Krishna",1003,6000)
# user.deposit(3000)
# user.withdraw(4000)
# user.display_balance()


# class Shape:
#     def Area(self):
#         pass

# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius=radius
    
#     def Area(self):
#         area=3.141*self.radius**2
#         print("The area of the circle is: ",area)

# class Reactangle(Shape):
#     def __init__(self,side1,side2):
#         self.side1=side1
#         self.side2=side2
#     def Area(self):
#         area=self.side1 * self.side2
#         print("The area of rectagle is: ",area)

# circle=Circle(3)
# circle.Area()
# rect=Reactangle(3,4)
# rect.Area()



# class Employee:
#     def __init__(self,name,id,salary):
#         self.name=name
#         self.id=id
#         self.salary=salary

#     def display(self):
#         print(f"Employee name is: {self.name}")
#         print(f"Employee id is: {self.id}")
#         print(f"Employee salary is {self.salary}")


# class Manager(Employee):
#     def __init__(self,name,id,salary,bonous):
#         super().__init__(name,id,salary)
#         self.bonous=bonous
    
#     def display(self):
#         super().display()
#         print(f"manger Bonous is: {self.bonous}")

# class Developer(Employee):
#     def __init__(self,name,id,salary,lang1,lang2):
#         super().__init__(name,id,salary)
#         self.lang1=lang1
#         self.lang2=lang2
#     def display(self):
#         super().display()
#         print(f"The first language is: {self.lang1}")
#         print(f"The second language is: {self.lang2}")

# emp=Employee("krishna",12,2000000)
# emp.display()

# manager=Manager("Debashis",23,4500000,500)
# manager.display()
# dev=Developer("Nayak",34,8090900,"python","c++")
# dev.display()


class Book:
    def __init__(self,title,author,isbn):
        self.title=title
        self.author=author
        self.isbn=isbn
    
    def display(self):
        print(f"Title: {self.title}, Author: {self.author}, ISBN: {self.isbn}")

class Library:
    def __init__(self,name):
        self.name=name
        self.list=[]
    
    def add_book(self,book):
        self.list.append(book)
        print(f"'{book.title}' is added to {self.name} Library")
    
    def remove_book(self,isbn):
        for book in self.list:
            if book.isbn == isbn:
                self.list.remove(book)
                print(f"'{book.title}' is removed from library")
                return
        print("Book not found")
     
    def display_books(self):
        print(f"Books available in {self.name} library")
        if not self.list:
            print("no books available")
        else:
            for book in self.list:
                book.display_books()

book1=Book("python","krishna","1234")
book2=Book("DS","Debashis","2344")
book3=Book("dsa","Nayak","4567")

my_library=Library("Gita Library")

my_library.add_book(book1)
my_library.add_book(book2)
my_library.add_book(book3)

my_library.display_books()

my_library.remove_book('2344')
my_library.display_books()
































