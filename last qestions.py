# . Design a banking system with:
# • An abstract base class Account with deposit(), withdraw(),
# calculate_interest().
# • Subclasses: SavingsAccount, CurrentAccount, FixedDepositAccount.
# • Each account must:
# o Encapsulate balance (private)
# o Provide controlled access through properties
# o Override interest calculation differently
# • Include a static method to validate amount.
# • Include a class method to update bank-wide interest policies.
# Demonstrate:
# • Polymorphic behavior by iterating through all account types
# • Preventing direct access to balance
# • Multiple interest strategies
from abc import ABC, abstractmethod
class account(ABC):
    intrest = 0.02
    def __init__(self, balance):
        self.__balance = balance
    def diposte(self, amount):
        self.__balance += amount
    def withdraw(self,amount):
        self.__balance -= amount
    def calulate_intrest(self):
        self.intrest += self.balance*self.intrest
    def getter(self):
        return self.__balance
    def setter(self,value):
        self.__balance = value
class savingaccount(account):
    pass
class currentaccount(account):
    pass
class fixed_deposit(account):
    pass
obj=account(2)
obj.withdraw()
obj.getter()
obj=savingaccount(1)
obj.math()nb


#  Build:
# • Vehicle base class
# • Car, Bike, Auto subclasses
# • A Driver class that contains a Vehicle
# • A Ride class that:
# o Calculates fare differently depending on the type of vehicle (polymorphism)
# o Stores driver + vehicle combination
# o Protects internal fare formula through encapsulation
# Also:
# • Use __str__ to print readable ride summaries.

class Vehicle():
    def __init__(self,num,b_fare):
        self.num = num
        self._b_fare = b_fare
    def Calculates_fare(self,distance):
        return self._b_fare * distance
    def __str__(self):
        return f"Vehicle:{self.num}
class car(Vehicle):
    def calculate_fare(self,distance):
        return(self.base_fare*(distance))+30
class bike(Vehicle):
    def calculate_fare(self,distance):
        return self.base_fare*(distance)
class auto(Vehicle):
    def calculate_fare(self,distance):
        return self.base_fare*(distance)+10
class driver:
    def __init__(self,name,lic_num):
        self.name=name
        self.lic_num=lic_num
    def __str__(self):
        return f"Driver:{self.name}"



