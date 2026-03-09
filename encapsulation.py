#### question 1 ####
# Create a BankAccount class that stores:
# • account number
# • balance (should not be directly modifiable)
# You must:
# 1. Make the balance attribute inaccessible from outside.
# 2. Provide functions to deposit/withdraw that validate the amount.
# 3. Prevent withdrawal if balance becomes negative.
# 4. Show what happens if someone tries to modify balance directly and why
# encapsulation prevents it.

class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
    def deposit(self,account):
        if account > 0:
            self.__balance=self.__balance+account
            return self.__balance
        else:
            print("low balance")
    def withdraw(self,account):
        if 0>account and account<=self.__balance:
            self.__balance=self.__balance-account
        else:
            print("evadhu ra nuvu")
    def getter (self):
        return self.__balance
    def setter(self,amount):
        self.__balance=amount
        return self.__balance
obj1=BankAccount('Bunny',10000)
print(obj1.deposit(500))
print(obj1.withdraw(500))
print(obj1.getter())
print(obj1.setter(5000))
print(obj1.getter())

#### question 2 ####
# Design a Student class where marks:
# • should always be between 0 and 100
# • should never be set directly
# Enable updating marks only through a controlled method that performs range checks.
# Demonstrate:
# • trying to assign marks manually
# • why encapsulation protects invalid states
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.__marks=0
        self.set_marks(marks)

    def set_marks(self,marks ):
        if 0>=marks or marks<=100:
            self.__marks=marks
            return self.__marks
        else:
            return 'invalid marks'
    def get_marks(self):
        return self.__marks
obj=Student('Bunny',10)
obj.set_marks(10)
obj.set_marks(45)
print(obj.get_marks())
obj1=Student('harsha',70)
obj1.set_marks(55)
print(obj1.get_marks())

#### question 3 ####
# Create a SecureFile class that:
# • stores content privately
# • provides a method read(password)
# • refuses access if the password is incorrect
# • logs an "Unauthorized attempt" internally (cannot be accessed from outside)
class securefile:
    def __init__(self,content,password):
        self.__password=password
        self.__content=content
    def getter(self,password):
        return password
    def setter(self,password):
        if password == self.__password:
            return self.__password
        else:
            return "invalid password"

obj=securefile('Bunny',10)
print(obj.getter("bunny"))

#### question 4 ####
# .Design an Employee class where:
# • salary is hidden
# • outsiders cannot read salary directly
# • use getter method that logs each access attempt
# • provide a method to update salary but only if the new salary is higher (prevent accidental downgrade)
class employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
    def getter(self):
        return self.__salary
    def update_salary(self,new_salary):
        if new_salary > self.__salary:
            self.__salary=new_salary
            return "salary updated"
        else:
            return "New salary must be higher than current salary"
obj=employee('Bunny',10)
obj.getter()
print(obj.getter())
print("the logs every access attempt")


#### question 5 ####
# Create a Product class where:
# • price cannot be negative
# • discount cannot exceed 70%
# • internal final price calculation should not be directly exposed
# Provide only one public method get_final_price().
class product:
    def __init__(self,name,price,discount):
        self.name=name
        self._price=price
        self.discount=discount
    def _price(self):
        return self._price
    def price1(self, value):
        if value < 0:
            return ValueError("Price cannot be negative.")
        self._price = value
    @classmethod
    def is_discount(cls,x):
        if x > 0 and x <= 70:
            cls.discount=x
        else:
            print("Not more than 70%")
    def get_final_price(self):
        return self._price
obj=product('Bunny',50,100)
print(obj.get_final_price())

#### question 6 ####
# Create a Character class with:
# • private _health
# • methods to damage(points) and heal(points)
# • health cannot drop below 0 or exceed max limit
# • expose only current health through a read-only getter

class character:
    def __init__(self,health):
        self.__health=health
    def damage(self,points):
        if 100<=points or points>0:
            self.__health=self.__health-points
            return self.__health
        else:
            return "health cannot be lower than health"
    def heal(self,points):
        return self.__health
    @property
    def healths(self):
        return self.__health
obj=character(200)
print(obj.damage(70))

#### question 7 ####
# Create:
# • An Engine class with private state like temperature
# • A Car class that uses an Engine but should:
# Not allow users to manipulate engine temperature
# Only expose methods like start_car() or cool_engine()
# Demonstrate why giving direct engine access is dangerous.

class engine:
    def __init__(self,temperature):
        self.__temperature=temperature
class car(engine):
    def start_car(self):
        print("start car")
    def cool_engine(self):
        print("cool engine")

obj=car(100)
print(obj.start_car)

#. Create a ShoppingCart class where:
# • items are stored privately
# • users cannot directly modify item list
# • only add/remove methods are allowed
# • provide a method to get a safe copy of the cart items (not direct reference to internal
# list)
class ShoppingCart:
    def __init__(self,item,item1,item2,item3):
        self.__item=item
        self.__item1=item1
        self.__item2=item2
        self.__item3=item3
        self.__list=[item,item1,item2,item3]
    def add(self,x_item):
        self.__list.append(x_item)
    def remove(self,y_item):
        self.__list.remove(y_item)
    def show_list(self):
        return self.__list
obj=ShoppingCart('apple','banana','mango','pineapple')
print(obj.show_list())
obj.remove('banana')
obj.add('engo')
print(obj.show_list())


#### question 9 ####
# Implement a class incorrectly first:
# • Attendance stored in a list
# • Exposed directly so any outside code can modify it
# Then redesign properly:
# • Make attendance private
# • Provide controlled methods for marking attendance only
# Explain the difference.















