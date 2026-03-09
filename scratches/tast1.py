n=555
if 100<=n<=1000:
    print(f"the number {n} is in range(100-1000).")
    if n%2==0:
        print(f"the number {n} is even")
        r=n%3
        print(f"divide by 3,r is {r}")
    else:
        print(f"the number {n} is odd")
        r=n%2
        print(f"divide by 2,r is {r}")
else:
    print(f"wrong number"

          




#single level heritence
class transport:
    def _init_(self, name, price):
        self.name = name
        self.price = price
    def move(self):
        print("vehicle are moving fast")
class bus(transport):
    def _init_(self, name, price,colour):
        super()._init_(name, price)
        self.colour = colour
    def move(self):
        print("bus moves slow")
class bike()
    pass

obj=bus('schoolbus', 10000, 'yellow')
obj.move()
print(obj.name)
obj.move()
print(obj.price)
obj1=transport('Bobby',120)
obj1.move()
print(obj1.name)
