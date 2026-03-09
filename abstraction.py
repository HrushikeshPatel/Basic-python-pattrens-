##### question 1 #######3
#Create a python application where we have one abstract class which contains 2 abstract methods,
# inherit this class into a concrete class and provide functionality for these abstract methods and invoke all the
# properties under the main method by providing Dynamic inputs

from abc import ABC, abstractmethod
from collections.abc import async_generator


class notification(ABC):
    @abstractmethod
    def send(self):
        pass
    @abstractmethod
    def recive(self):
        pass
class notify(notification):
    def send(self):
        print("Notify")
    def recive(self):
        print("Notifyed")
obj1=notify()
obj1.send()
obj=notify()
obj.recive()

##### question 2 #######
#Create a python application where we have one abstract class which contains 2 abstract methods and
# one defined method, inherit this class into a concrete class and provide functionality for
# these abstract methods and invoke all the properties under the main method by providing Dynamic inputs.

from abc import ABC,abstractmethod
class notify(ABC):
    @abstractmethod
    def send(self):
        pass
    @abstractmethod
    def recive(self):
        pass
    def main(self):
        print("hiiii")
class notification(notify):
    def send(self):
        print("Notify")
    def recive(self):
        print("Notifying")
obj=notification()
obj.send()
obj=notification()
obj.recive()
obj=notification()
obj.main()

##### question 3 #######
#Create a python application where we have one abstract class which contains 2 abstract methods
# one defined method and one parameterized constructor, inherit this class into a concrete class and
# provide functionalityfor these abstract methods and invoke all the properties under the main method
# by providing Dynamic inputs.

from abc import ABC,abstractmethod
class notify(ABC):
    def __init__(self, message):
        self.message = message
    @abstractmethod
    def send(self):
        pass
    @abstractmethod
    def recive(self):
        pass
    def main(self):
        print("Notify")
    def hi(self):
        print("Hi")
class notification(notify):
    def send(self):
        print("Notify")
    def recive(self):
        print("Notifying")
obj1=notification("test")
obj1.recive()
obj=notification("test")
obj.main()
obj3=notification("test")
obj3.hi()

##### question 4 #######
# Create a python application where we have one abstract class, it contains 2 abstract methods,
# and inherit this class into another abstract class that contains 2 more abstract methods, one defined method,
# and one parameterized constructor, then inherit this class into a concrete class, provide partial functionality
# for the first abstract class and complete functionality for second abstract
# class and then invoke all the properties under the main by providing dynamic inputs

from abc import ABC,abstractmethod
class notify(ABC):
    @abstractmethod
    def send(self):
        pass
    @abstractmethod
    def recive(self):
        pass
from abc import ABC,abstractmethod
class notification(notify,ABC):
    def __init__(self, message):
        self.message = message
    @abstractmethod
    def sender(self):
        pass
    @abstractmethod
    def reciver(self):
        pass
    def main(self):
        print("Notify")
class messanger(notification):
    def send(self):
        print("Notify")
    def recive(self):
        print("Notify")
    def sender(self):
        print("Notify")
    def reciver(self):
        print("Notify2")
obj=messanger("hi")
obj.sender()
obj1=messanger("hi")
obj1.recive()

##### question 5 #######
# Create a python application where we have one concrete class, it contains one parameterized
# constructor and one defined method, inherit this class into an abstract class that contains one
# parameterized constructor, one defined method, and two abstract methods, and inherit this class into
# another concrete class to provide functionality and then invoke all the properties under main method by providing dynamic inputs.

class bunny:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def doll(self):
        print("Bunny")
from abc import ABC,abstractmethod
class harsha(ABC,bunny):
    def __init__(self,hight):
        self.hight = hight
    @abstractmethod
    def call(self):
        pass
    @abstractmethod
    def main(self):
        print("Harsha")
    def hi(self):
        print("Hi")
class sunny(harsha):
    def call(self):
        print("harsha")
    def main(self):
        pass
obj=sunny(8)
obj.main()
obj1=sunny(8)
obj.call()
obj2=sunny(8)
obj2.main()


##### question 5 #######
# Create a python application where we have one abstract class, which contains one parameterized constructor,
# one defined method, and two abstract methods, we also have one concrete class which contains one defined method
# and one parameterized constructor, then inherit both these classes into another concrete class to provide functionality
# for abstract methods and invoke all the properties under main method by providing dynamic inputs

from abc import ABC, abstractmethod
class sunny(ABC):
    def __init__(self,age):
        self.age = age
    def m1(self):
        print("Sunny is good boy ")
    @abstractmethod
    def m2(self):
        print("hi")
    @abstractmethod
    def m3(self):
        print("bye")
class harsha(sunny):
    def __init__(self,height):
        self.height = height
    def m2(self):
        print("hi")
    def m3(self):
        print("bye")
class bunny(sunny):
    def m2(self):
        print("hi")
    def m3(self):
        print("bye")
obj=harsha(8)
obj.m3()
obj2=harsha(8)
obj2.m2()
obj3=harsha(8)
obj3.m3()

# Create a python application where we have one abstract class which contains three abstract methods
# and one parameterized constructor, inherit this class into three different concrete classes, and provide
# functionalities for all abstract methods in each class. We also have one concrete class test which contains
# a method display with parameter as Abstract class object and returns Abstract class,  invoke this method under
# main with the appropriate object input as a parameter and then this method has to invoke all the abstract class’
# properties with respect to the parameter passed statically.
from abc import ABC, abstractmethod
class B(ABC):
    def __init__(self,age):
        self.age = age
    @abstractmethod
    def m1(self):
        print("hello")
    @abstractmethod
    def m2(self):
        print("hii")
    @abstractmethod
    def m3(self):
        print("Byeee")
class messanger(B):
    def m1(self):
        print("hello")
    def m2(self):
        print("hii")
    def m3(self):
        print("Byeee")
class notification(B):
    def m1(self):
        print("hello")
    def m2(self):
        print("hii")
    def m3(self):
        print("Byeee")
class Bunny(B):
    def m1(self):
        print("hello")
    def m2(self):
        print("hii")
    def m3(self):
        print("Byeee")
class test(Bunny):
    def display(self):
        print("Bunny")


# Create a python application where we have one abstract class which contains three abstract methods
# and one parameterized constructor, inherit this class into three different concrete classes, and provide
# functionalities for all abstract methods in each class. We also have one concrete class test which contains
# a method display with parameter and Abstract class object and returns Abstract class,  invoke this method under
# main with the appropriate object input as a parameter and then this method has to invoke all the abstract class’
# properties with respect to the parameter passed Dynamically.







