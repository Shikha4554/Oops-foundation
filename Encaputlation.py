class Bank:
    __name='SBI'
    __loc='Noida'
    __IFSC='SBINO9334909309'

    @classmethod
    def bank_info(cls):
        print(f'Bank name is {cls.__name}')
        print(f'Bank location is {cls.__loc}')
        print(f'IFSC code is {cls.__IFSC}')

ob1=Bank()
Bank.bank_info()

class SBI:
    def __init__(self,bal,pin):
        self.__bal=bal
        self.__pin=pin
    def get_balance(self):
        print(f'Current balance is {self.__bal}')
    def check_pin(self):
        user_pin=int(input("Enter the pin"))
        if self.__pin==user_pin:
            return self.withdraw()
        else:
            print("Invalid pin")
    def withdraw(self):
        print(f'proceeding to withdraw')
        self.amount=int(input("Enter amount"))
        if self.amount>self.__bal:
            print(f"Can't withdraw")
        else:
            self.__bal=self.__bal-self.amount
            return self.__bal

ob2=SBI(4567,8900)
ob2.check_pin()
ob2.get_balance()

#Propery decorator
class Person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age

    @property
    def name(self):  
        return self.__name
    
    @property
    def age(self):
        return self.__age
    
    @age.setter#use for modify the property methods, with this method assignemnt is not possinle
    def age(self,new):
        self.__age=new
    @name.setter
    def name(self,new):
        self.__name=new
    
    @age.deleter
    def age(self):
        del self.__age

    @property
    def show(self):
        print(f"name is {self.__name}")
        print(f"age is {self.__age}")
    
ob3=Person("cvbjdsf",89)
ob3.show
ob3.name="fhfhj"
ob3.age=90
print(ob3.name)
del ob3.age
print(ob3.age)