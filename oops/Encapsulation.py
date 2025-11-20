'''Create a class BankAccount with attributes __balance and account_holder.
Only allow deposits and withdrawals through methods.
Prevent direct balance modification.

class BankAccount:
    def __init__(self,balance,account_holder):
        self.__balance=balance
        self.account_holder=account_holder
        print(f"Account Holder name is {self.account_holder} available balance is {self.__balance}")

    def deposit(self,amount):
        if amount>0:
            self.__balance += amount
            print(f"The total amount is {self.__balance}")
        else:
            print("Zero will be not credited")

    def withdraw(self,amount):
        if amount>0:
            self.__balance -= amount
            print(f"The rest amount is {self.__balance}")
        else:
            print("Invalid balance")
    
acc=BankAccount(3000,"Krishna")
acc.deposit(2000)
acc.withdraw(1000)'''

#STUDENT---------------------------
''' Make a class Student with private attributes __marks and __grade.
Use getter and setter methods to control updates (marks should be between 0–100).

class Student:
    def __init__(self,name,marks,grade):
        self.name=name
        self.__marks=marks
        self.__grade=self.__calculate_grade()

    def set_mark(self,marks):
        if self.__marks>0:
            self.__marks=marks
            self.__grade=self.__calculate_grade()

    def get_marks(self):
        return self.__marks
    def get_grade(self):
        return self.__grade


    def __calculate_grade(self):
        if self.__marks>90:
            return "A"
        elif self.__marks>80:
            return "B"
        elif self.__marks>75:
            return "C"
        elif self.__marks>50:
            return "D"
        else:
            return"Fail"

s1=Student("Krishna",85,"A")
print(f"name {s1.name} Marks are {s1.get_marks()} Grade is {s1.get_grade()}")
s1.set_mark(20)
print(f"Updated Grade is {s1.get_grade()}")'''


'''
Design a class Laptop that hides its private data: __battery_health and __password.
Allow changing password securely and viewing battery health via a public method only.
class Laptop:
    def __init__(self,brand,battery_health,password):
        self.brand=brand
        self.__battery_health=battery_health
        self.__password=password

    def check_battery(self):
        print(f"Your battery health = {self.__battery_health}%")

    def change_pass(self,old_pass,new_pass):
        if old_pass==self.__password:
            self.__password=new_pass
            print(f"Your password has been successfully chaged")
        else:
            print("incorrect password")

l1=Laptop("HP",86,"abcd")
print(l1.brand)
l1.check_battery()
l1.change_pass("abcd","1234") 
'''

'''
Create a class EWallet where users can check their balance but not directly modify it.
Only add_money() and make_payment() methods should change balance.

class Ewallet:
    def __init__(self,user,balance):
        self.user=user
        self.__balance=balance

    def add_money(self,amount):
        if amount >0:
            self.__balance += amount
            print(f"Upadted balance is {self.__balance}")
        else:
            print("this amount is not to be credit your account")

    def make_payment(self,amount):
        if amount>0:
            self.__balance -= amount
            print(f"Your Payment has done and available balance is {self.__balance}")
        else:
            print("add some money")

Gpay=Ewallet("Krishna ",2000)
Gpay.add_money(1000)
Gpay.make_payment(3000) '''

'''
Build a class Car with private variables for __engine_status and __fuel_level.
start_car() should check fuel level before starting the engine.

class Car:
    def __init__(self,brand,engine,fuel_level):
        self.brand=brand
        self.__engine=engine
        self.__fuel_level=fuel_level

    def check_engine(self):
        return self.__engine

    def fuel_check(self):
        return self.__fuel_level

    def start_car(self):
        if self.__fuel_level > 0:
            print("car is ready to start")
        else:
            print("fuel is not enough")

car=Car("Toyota","Good",50)
print(f"Your car brand is {car.brand}, engine status is {car.check_engine()}, Fuel status is {car.fuel_check()}")
car.start_car()
'''
