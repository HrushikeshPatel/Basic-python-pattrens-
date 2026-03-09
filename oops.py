###### Example ######
#hierarchy model
class transport:
    def move(self):
        print("transport")
class bus(transport):
    def move(self):
        print("bus")
        super().move()
class bike(bus):
    def move(self):
        print("bike")
        super().move()
obj=bike()
obj.move()
obj1=bus()
obj1.move()

######question 1 ######
#Create a class Animal with make_sound() and derived classes Dog, Cat, Cow that
# override it.
# Demonstrate polymorphism by iterating over a list of different animal objects and calling
# make_sound().
class animal:
    def make_sound(self):
        print("animal")
class Dog(animal):
    def make_sound(self):
        print("dog")
class Cat(animal):
    def make_sound(self):
        print("cat")
class cow(animal):
    def make_sound(self):
        print("cow")
def make_call(a):
    a.make_sound()
obj=cow()
obj.make_sound()
obj1=Dog()
obj.make_sound()
obj2=Cat()
obj.make_sound()

######question 2 ######
# Write a function operate(device) that calls device.start().
# Pass in objects of Car, Computer, and WashingMachine — all of which define a start()
# method, but share no inheritance relationship.
# Show that Python’s polymorphism works through behavior, not type.
class Car:
    def start(self):
        print("car is stated")
class Computer:
    def start(self):
        print("computer is stated")
class WashingMachine:
    def start(self):
        print("washing machine is stated")
def operate(device):
    device.start()
obj=Computer()
(operate(obj))
obj1=Car()
(operate(obj1))
obj2=WashingMachine()
obj2.start()

######question 3 ######
# Create a Vector class that supports:
# • + operator → add coordinates
# • == operator → compare equality
# Show how operator overloading gives natural polymorphism to user-defined classes.

class vector:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def __add__(self,plus):
        return (self.a + plus.a+ self.b + plus.b)
    def __eq__(self, plus):
        return (self.a == plus.a and self.b == plus.b)
v1=vector(1, 2)
v2=vector(2, 2)
print(v1+v2)
print(v1==v2)

###### question 4 ######
# Create a base class Transport with move() and derived classes Bus and Bike that
# override it but also call the parent implementation using super().
# Show the combination of reuse + custom behavior.
class Transport:
    def __init__(self, start,end):
        self.start = start
        self.end = end
    def move(self):
        print("transport is started")
class bus(Transport):
    def __init__(self, start,end,repair):
        super().__init__(start,end)
        self.repair = repair
    def move(self):
        print("bus got repair")
class bike(Transport):
    def __init__(self, start,end,repair,midstop):
        super().__init__(start,end)
        self.midstop = midstop
    def move(self):
        print("bike is stoped")
obj=Transport(1,2)
obj.move()
obj=bus(1,2,3,)
obj.move()
obj=bike(1,2,3,4)
obj.move()


######question 5 #####
#  Using the abc module, create an abstract class Notification with send().
# Implement subclasses EmailNotification, SMSNotification, PushNotification — each
# with its own send() logic.
# Demonstrate polymorphism by looping over all and calling send().
from abc import ABC, abstractmethod
class notification(ABC):
    def __init__(self, message):
        self.message = message
    def send(self):
        print("message")
class EmailNotification(notification):
    def __init__(self, message, email):
        super().__init__(message)
        self.email = email
    def send(self):
        print("Email message")
class SMSNotification(notification):
    def __init__(self, message, email, number):
        super().__init__(message)
        self.number = number
    def send(self):
        print("Sms message")
class PushNotification(notification):
    def __init__(self, message, email, number, insta):
        super().__init__(message)
        self.insta = insta
    def send(self):
        print("Push message")
notification = [EmailNotification("printed",1), EmailNotification("hello",1), SMSNotification("hi",2,3),
                PushNotification("bye",1,2,3)]
for i in notification:
    i.send()

######question 5 #####
#  Using the abc module, create an abstract class Notification with send().
# Implement subclasses EmailNotification, SMSNotification, PushNotification — each
# with its own send() logic.
# Demonstrate polymorphism by looping over all and calling send().
from abc import ABC, abstractmethod
class notification(ABC):
    def send(self):
        print("message")
class EmailNotification(notification):
    def send(self):
        print("Email message")
class SMSNotification(notification):
    def send(self):
        print("Sms message")
class PushNotification(notification):
    def send(self):
        print("Push message")

notification=[EmailNotification(),SMSNotification(),PushNotification()]
for obj in notification:
    obj.send()

######question 6 #####
# Base class Payment with process(amount)
# • Subclass CreditCardPayment adds process(amount, card_type)
# Demonstrate what happens when overriding with different signatures and how Python
# handles it.

class payment_with_process:
    def __init__(self, amount):
        self.start = amount
    def pay(self):
        print("payment is started")
class CreditCardPayment(payment_with_process):
    def __init__(self, amount,card_type):
        super().__init__(amount)
        self.card_type = card_type
    def pay(self):
        print("credit card payment is started")
def operate(self):
    device.start()
obj=CreditCardPayment(1,'rupay')
obj.pay()
obj1=payment_with_process(1)
obj1.pay()
def operate(device):
    device.start()


###### question 7 ######
# Class Sorter with change(strategy) method. Separate strategy classes: BS, MS, QS,
# each implementing a different logic method.
# Demonstrate how polymorphism can be achieved without inheritance by using
# interchangeable strategy objects.
class sorter:
    def change_strategy(self):
        print("sorter is started")
class BS:
    def change_strategy(self):
        print("BS is started")
class MS:
    def change_strategy(self):
        print("MS is stated")
class QS:
    def change_strategy(self):
        print("QS is stated")

def x(obj):
    obj.change_strategy()
obj=sorter(1)
obj.change_strategy()
obj1=MS()
obj1.change_strategy()
obj2=BS()
obj2.change_strategy()

######question 8 ######
# Base Account → withdraw()
# Subclass SavingsAccount → modifies withdraw()
# Subclass PremiumSavingsAccount → overrides again but calls parent using super()
# Show how polymorphism works across multiple levels.

class account:
    def __init__(self, amount, card_type):
        self.amount = amount
        self.card_type = card_type
    def withdraw(self):
        print("withdraw is started")
class savingsAccount(account):
    def __init__(self, amount , card_type,savings):
        super().__init__(amount,card_type)
        self.savings = savings
    def withdraw(self):
        print("Savings amount is.....")
class PremiumSavingsAccount(account):
    def __init__(self, amount, card_type, savings, premium):
        super().__init__(amount,card_type)
        self.premium = premium
    def withdraw(self):
        print("Premium savings amount is.....")
        super().withdraw()
obj=account(100,'rupay')
obj.withdraw()
obj1=savingsAccount(1,'rupay',23000)
obj.withdraw()
obj2=PremiumSavingsAccount(1,'rupay',34567,'yes')

######question 9######
#  Create a function draw(shape) that works for objects of classes Circle, Square, and
# Rectangle,
# each implementing a draw() method.
# Add another unrelated class Car with draw() and pass it — what happens and why?

class circle:
    def __init__(self, radius):
        self.radius = radius
    def draw(self):
        print("circle radius is")
class square(circle):
    def __init__(self,radius, side):
        super().__init__(radius)
        self.side = side
    def draw(self):
        print("side of square is...")
class rectangle(circle):
    def __init__(self,radius,side,height,width):
        super().__init__(radius)
        self.height = height
        self.width = width
    def draw(self):
        print("rectangle is started")
class car:
    def draw(self):
        print("car is started")
def draw(shape):
    shape.draw()
obj=square(2,'right')
draw(obj)
obj1=car()
draw(obj1)
obj2=rectangle(2,'right',100,100)
draw(obj2)

######question 10######
#Design a polymorphic system for payment handling (UPI, Card, Cash) — all have a
#pay() method.
#Now implement a version that checks types explicitly using isinstance() before calling
#pay().
#Compare both designs and explain why one breaks the spirit of polymorphism.




## write a program that should cover all of this inheritence, encapuslation, polymor
class Bank:
    def __init__(self, amount):
        self.__amount = amount
    def getter(self):
        return self.__amount
class B(Bank):
    def __init__(self, amount, card_type):
        super().__init__(amount)
        self.__card_type = card_type
    def getter(self):
        return self.__card_type
obj=Bank(2)
print(obj.getter())
obj1=B(2,'right')
print(obj.getter())
print(obj1.getter())
obj= Bank(2)
obj.getter()

