class Address:
    def __init__(self,state,loc,pin):
        self.state=state
        self.loc=loc
        self.pin=pin
#aggegration:
addr =Address("UP","Gonda",7899)
class Person:
    def __init__(self,name,age,addr):#addr is object here we are passing it
        self.name=name
        self.age=age
        self.address=addr #self.address=Address("UP","Gonda",7899) it is compositon

p1=Person("Rohit",28,addr)

print(p1.name,p1.age,p1.address.state)