'''
Create a base class Employee with name, id, and salary.
Inherit it in Manager and Developer classes with additional attributes and method
class Employee:
    def __init__(self,name,emp_id,salary):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary
    
    def display_info(self):
        print(f"Name is {self.name}, employe id is {self.emp_id}, salary is {self.salary}")

class Manager(Employee):
    def __init__(self,name,emp_id,salary,team_size):
        super().__init__(name,emp_id,salary)
        self.team_size=team_size
    
    def display_info(self):
        super().display_info()
        print(f"Team size is {self.team_size}")

class Developer(Employee):
    def __init__(self,name,emp_id,salary,code_lang):
        super().__init__(name,emp_id,salary)
        self.code_lang=code_lang

    def display_info(self):
        super().display_info()
        print(f"Coding language is {self.code_lang}")

m1=Manager("Krishna",1234,19000,450)
d1=Developer("Debashis",901,18908,"java")
m1.display_info()
d1.display_info()
'''
''' 
Build a parent class Appliance with attributes like brand and price.
Inherit it in WashingMachine, Refrigerator, and Oven classes with their own specific features.
class Appliance:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    
    def display_info(self):
        print(f"Your Appliance brand is {self.brand}, price is {self.price}")

class WashingMachine(Appliance):
    def __init__(self,brand,price,wm_Model):
        super().__init__(brand,price)
        self.wm_Model=wm_Model
    
    def display_info(self):
        super().display_info()
        print(f"Your washingmachine's model is {self.wm_Model}")

class Refrigerator(Appliance):
    def __init__(self,brand,price,Ref_Model):
        super().__init__(brand,price)
        self.Ref_Model=Ref_Model
    
    def display_info(self):
       super().display_info()
       print(f"Refrogerator Model is {self.Ref_Model}")

wm=WashingMachine("samsung",10000,"WM001")
ref=Refrigerator("LG",8000,"LG001")
wm.display_info()
ref.display_info()
'''
''' 

'''