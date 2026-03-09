from contextlib import contextmanager
@contextmanager
def __enter__(self,file):
    self.file = file
    self.file="none"
def __exit__ (self,value):
    self.value=value
    print("context manager exited")
with open("s.txt","r") as f:
    print("hello")


class shape:
    def area(self,num):
        raise NotImplementedError
    def validate(self,num):
        if num<0:
            raise TypeError
        self.num=num
class rectangele(shape):
    def validate(self):
        super().area(self)
        print("rectangle")
obj=shape()
obj.validate(-2)







