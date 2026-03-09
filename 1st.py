# Create a class Student with instance attributes name and marks.
# Add an instance method is_passed() that returns True if marks > 40.
# Then create 2 student objects and print whether each has passed or failed.

class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def is_passed (self):
        if self.marks>40:
            return True
        return False
s=student("harsha",20)
s1=student("bunny",70)
print(s.is_passed())
print(s1.is_passed())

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







