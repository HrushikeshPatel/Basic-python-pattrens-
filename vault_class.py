class vault():
    s_name=""
    li=list()
    def __init__(self,name,vid,pin,credits):
        self.name=name
        self._vid=vid
        self.__pin=pin
        self.__credits=credits
        self.li.append(self)
    def add_credits(self,amount):
        if amount>0:
            self.__credits=amount
            return self.__credits
        else:
            return"enter the amount"
    def use_credits(self,pin):
        if pin=self.__pin and amount<=self.__credits:
            self.__cedits>=amount
        else:
            print("the amount is exit")
