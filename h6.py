import hi.h3 as h3

class A(h3.employee):
    def __init__(self, name):
        super().__init__(name)
obj=h3.employee("hr")
obj1=A("hr1")
obj.m1()
obj1.m1()