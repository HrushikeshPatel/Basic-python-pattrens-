## Qestion-1 ###
# Create a class Person whose constructor takes age as an argument. Raise a
# ValueError if the age is less than 0
class person:
    def __init__(self,age):
        self.age = age
        if age <0:
            raise ValueError("age cannot be negative")
obj=person(10)
print(obj.age)

## Qestion-2 ###
# Write a function named find_length(obj) that uses a loop to calculate the
# length of the given object without using the built-in len() function. The
# function should return the calculated length if the object is iterable. If a
# non-iterable object such as an integer is passed, the function should raise and
# handle a TypeError, and print an appropriate error message explaining what
# happens when an integer is sent as input
def find_length(obj):
    try:
        c=0
        for i in obj:
            c+=1
        return c
    except TypeError:
        print("TypeError")

print(find_length("python"))
print(find_length([1,2,3,4,5,6]))
find_length(10)

### Qestion-3 ###
# Create a class Student with an attribute marks. Implement a method
# set_marks(marks) that raises a ValueError if marks are not in the range 0 to 100
class student:
    def __init__(self, marks):
        if marks < 0 or marks > 100:
            raise ValueError('marks must be 0 or 100')
        self.marks = marks
    def set_marks(self):
        pass
obj = student(60)
print(obj.marks)

### Qestion-4 ###
# Create a custom exception named InvalidAgeError. Create a class Voter with a
# method check_eligibility(age) that raises this exception if age is less than 18.

class InvalidAgeError(Exception):
    pass
class voter:
    @staticmethod
    def check_eligibility(age):
        if age < 18 :
            raise InvalidAgeError("not eligible to vote")
        return "Eligible to vote"
try:
    print(voter.check_eligibility(16))
except InvalidAgeError as e:
    print(e)

### Qestion-5 ###
# Create a class  with an attribute balance. Implement a method
# withdraw(amount) tBankAccounthat raises an exception if the withdrawal amount is greater
# than the available balance.
class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    def withdraw(self, amount):
        if amount > self.balance:
            raise Exception("insufficient balance")
        self.balance -= amount
        return self.balance
account=BankAccount(100)
print(account.withdraw(50))

### Qestion-5 ###
# Create a class PasswordValidator with a method validate(password). Raise an
# exception if the password length is less than 8 characters.
class PasswordValidator:
    def validate_password(self, password):
        if len(password) > 8:
            raise Exception("password must be at least 8 characters")
        return password
validator = PasswordValidator()
print(validator.validate_password("bunny@12"))

### Qestion-6 ###
# Create a class UserInput with a method get_integer(value). Handle ValueError
# and TypeError using separate except blocks.
class UserInput:
    def get_integer(self,value):
        try:
            return int(value)
        except ValueError:
            return "value must be an integer"
        except TypeError:
            return "value must be an integer"
ui=UserInput()
print(ui.get_integer(100))
print(ui.get_integer("abc"))
print(ui.get_integer(None))

### Qestion-7 ###
# Create a base class Shape with a method area() that raises
# NotImplementedError. Create a child class Rectangle that overrides and
# implements the area method.
# class shape:
#     def area(self):
#         raise NotImplementedError("successfully implemented")
# class Rectangle(shape):
#     def area(self):
#         print("")
# obj=shape()
# print(obj.area())

### another type ###
class shape:
    def area(self):
        raise NotImplementedError("sucessfully implemented")
class Rectangle(shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
rect = Rectangle(5, 4)
print(rect.area())

### Qestion-8 ###
# Create a class Service with a method that calls another method which raises an
# exception. Catch and handle the exception in the Service class.
class Service:
    def m1(self):
        raise Exception("something wrong")
    def m2(self):
        try:
            self.m1()
        except Exception as e:
            return e
service=Service()
print(service.m2())

### Qestion-9 ###
# Create a class Transaction with a method process() that uses try, except, and
# finally blocks to ensure a cleanup message is always printed.
class Transaction:
    def  process(self):
        try:
            print("processing transaction")
            raise Exception("transaction")
        except Exception as e:
            return e
        finally:
            print("cleanup completed")
obj=Transaction()
obj.process()

### Qestion-10 ###
# Create a class LoginSystem with a method login(password) that raises an
# exception for an incorrect password and handles the exception outside the class.
class LoginSystem:
    def login(self,password):
        if password !="bunny":
            raise Exception("something wrong")
        return "login successful"
try:
    system=LoginSystem()
    print(system.login("bunny"))
except Exception as e:
    print(e)



