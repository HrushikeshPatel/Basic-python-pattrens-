class Employee:
     bonus_rate=0.1
     def _init_(self, name, base_salary):
         self.name = name
         self.base_salary = base_salary
     def final_salary(self):
         return self.base_salary + (self.base_salary*self.bonus_rate)
     @classmethod
     def update_bonus(cls,new_rate):
         cls.bonus_rate=new_rate
     @staticmethod
     def is_Valid(sal):
         if sal>0:
             return True
         return False
e1=Employee("John",100)
print(e1.bonus_rate)
print(e1.final_salary())
e1.update_bonus(0.3)
print(e1.bonus_rate)
print(e1.final_salary())
print(Employee.is_Valid(e1.base_salary))
