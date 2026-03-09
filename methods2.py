# Create a class Student that:
# •	Keeps track of the total number of students created.
# •	Determines whether a student passed or failed based on a shared passing mark.
# •	Provides a method to curve marks by increasing everyone’s marks by a percentage.
# •	Has a utility to convert marks (0–100) into letter grades (A, B, C, etc.).
# Demonstrate:
# 1.	Creating multiple students.
# 2.	Applying a grading curve.
# 3.	Displaying updated results with letter grades.

class student:
    total_students=0
    passing_marks=40
    perc=10
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        self.total_students+=1
    def passing(self):
        if self.passing_marks <=self.marks:
            print("Pass")
        else:
            print("Not Pass")
    def c_marks(self):
        self.marks+=self.marks*self.perc
    @staticmethod
    def check_marks(a):
        if 90<=a<=100:
            print("A grade")
        elif 80<=a<=90:
            print("B grade")
        elif 70<=a<=80:
            print("C grade")
obj1=student("John",100)
obj1.passing()
obj2=student("varun",30)
obj2.passing()

##### qestion 5 #####
# Create a class Course that:
# •	Tracks total courses created.
# •	Each course has a title, duration, and enrolled_students.
# •	Provides a method to enroll a new student.
# •	Allows updating the minimum duration for a valid course across all instances.
# •	Has a static function to check if a given duration is realistic (not negative, not too large).
# Demonstrate:
# 1.	Creating multiple courses.
# 2.	Enrolling students.
# 3.	Updating minimum duration and checking durations.
class course:
    total_students= 0
    def __init__(self,title,duration):
        self.title=title
        self.duration=duration
        self.students=[]
    def enroll(self,name):
        self.students.append(name)
        course.total_students=self.total_students + 1
        print(f"Enroll {name}")
    @classmethod
    def update_total_students(cls,new_duration):
        cls.new_duration=new_duration
    @staticmethod
    def check_duration(hour,duration):
        if hour>duration or hour<0:
            return False
        else:
            return True
obj1=course("Python",1)
obj1.enroll("bunny")
print(course.total_students)
print(obj1.check_duration(1,2))


##### qestion 2 #####
# Design a class Product that:
# •	Maintains a base tax rate applicable to all products.
# •	Each product has a name and base price.
# •	Has a method to compute final price including tax.
# •	Can change tax rate for all products using one method.
# •	Includes a function to check whether a given price is valid or not (non-negative and realistic).
# Demonstrate:
# 1.	Creating multiple products.
# 2.	Changing the tax rate.
# 3.	Showing updated prices and validity checks

class product:
    tax_rate=10
    def __init__(self,name,base_price):
        self.name=name
        self.base_price=base_price
    def update_price(self):
        return self.base_price+(self.base_price*self.tax_rate)/100
    @classmethod
    def change_tax(cls,new_tax):
        cls.tax=new_tax
    @staticmethod
    def value(price):
        if price<0:
            return "not valid price"
        else:
            return price
obj=product("Python",20000)
print(obj.base_price)
print(obj.update_price())
product.change_tax(50)
print(obj.update_price())


##### qestion 6 #####
# Design a class Vehicle that:
# •	Keeps a record of service charge rate common to all vehicles.
# •	Each vehicle has a model, kilometers_run, and service history.
# •	Has a function to calculate service charge based on km and rate.
# •	Provides a method to update the service rate for all vehicles.
# •	Provides a static tool to check if a vehicle model is eligible for service (not older than 15 years).
# Demonstrate:
# 1.	Creating vehicles with different km and models.
# 2.	Updating the service rate.
# 3.	Showing charges and eligibility checks.
class vehicle:
    service_charge=2000
    def __init__(self,model,km,history):
        self.model=model
        self.km=km
        self.history=history
    def charge(self,rate):
            print(self.km*rate+self.service_charge)
    @classmethod
    def update_rate(cls,new_charge ):
        cls.service_charge=new_charge
    @staticmethod
    def vech_reg(year):
        if year > 15:
            return True
        else:
            return False
obj1=vehicle("pulser",7000,1200)
obj2=vehicle("rider",1300,500)
obj1.charge(20)
obj2.charge(20)
print(obj1.vech_reg(obj1.history))


##### qestion 6 #####
# Build a Loan class that:
# •	Has a common interest rate for all loans.
# •	Each object stores borrower name and principal.
# •	Calculates total payable amount.
# •	Provides a function to update the interest rate.
# •	Provides a static function to check loan eligibility (e.g., salary > certain threshold).
# Demonstrate:
# 1.	Creating multiple loan accounts.
# 2.	Updating interest rates.
# 3.	Checking eligibility and total repayment for borrowers.
class loan:
    common_intrest=10
    def __init__(self,name,principal):
        self.name=name
        self.principal=principal
    def total_amount(self):
        return self.principal+(self.principal * self.common_intrest)/100
    @classmethod
    def update_intrest(cls,new_intrest):
        cls.common_intrest=new_intrest
    @staticmethod
    def loan_verify(loan):
        salary=int(input("Enter the salary:"))
        if loan.principal<salary*20:
            print("you are Eligible for loan")
            print(f"your loan amount is:{loan.total_amount(obj1)}")
        else:
            print("you are not Eligible for loan")
obj1=loan("bunny",50000)
obj1.update_intrest(15)
obj1.loan_verify(obj1)

































