# Create a class Course with:
# • total_students -> accessible by all the objects as a common value
# • student_name -> each student should have different name
# • enroll() -> should only be able to call with objects and increments  total_students(on class level)
# • show_total(cls) -> prints total_students(on class level)
# • methond which checks if the person is passed or failed based on the “marks” parameter
class course:
    total_students=0
    def __init__(self,names):
        self.names = names
    @classmethod
    def enroll_courses(cls):
        cls.total_students = cls.total_students + 1
    @classmethod
    def show_total(cls):
        return (cls.total_students)
    @staticmethod
    def check (marks):
        if marks>2:
            print("pass")
        else:
            print("fail")
print(course.show_total())

# A class “Employee” needs to store the name and salary of each employee.
# You also want a single function that can create an employee object directly from a
# formatted string like “Prabhas-50000” - - -
# Also create a method which fetches the “company_name”(which is common for
# all the employees) and return the values when called
# Create a variable “increment” which is common for all the employees, and a
# method “update_salary”, which increments the employee’s salary by the percent
# of increment variable
# Also create a methods which is not dependent on the objects or the class, when
# called checks if the parameter in the method sis >50000, and if so Prints “Rich
# Guy” else Prints “Poor Guy”
# Demonstrate all the method working above by implementing the class and calling all
# the methods and printing required values
class employee:
    company_name="CvCorp"
    increment=0.2
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    @classmethod
    def withstr(cls,s):
        name,salary=s.split("-")
        return cls(name,int(salary))
    @classmethod
    def getcompany(cls):
        return cls.company_name
    def update_salary(self):
        self.salary=self.salary+(self.salary*self.increment)
    @staticmethod
    def m1(sal):
        if sal>50000:
            print("Rich Guy")
        else:
            print("Poor Guy")
obj

