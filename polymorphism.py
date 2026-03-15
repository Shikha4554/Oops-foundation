#Method overloading

#By using default argument
class Arithmentic:
    @staticmethod
    def add(a,b,c=0):
        print(a+b+c)
a1=Arithmentic()
a1.add(1,2)
a1.add(2,3,5)

#By using args and kwargs
class Arithmentic:
    @staticmethod
    def add(*args,**kwargs):
        print(sum(args))
        print(sum(kwargs.values()))
a1=Arithmentic()
a1.add(1,2)
a1.add(2,2,3)

#Mehtod Overiding
class Animal:
    def sound(self):
        print("Animal makes sound")

class Human():
    def sound(self):
        print("Human makes sound")
class Dog():
    def sound(self):
        print("Dogs makes sound")

ob1=Dog()
ob2=Human()
ob1.sound()
ob2.sound()

#Duck typing:No inheritence
class Human:
    def speak(self):
        print("Human speaks...!")
class Duck:
    def spaek(self):
        print("Duck quacks....!")

h1=Human()
d2=Duck()

print(h1.speak())
print(d2.spaek())

#Operator overloading
class Arithmetic:
    def __init__(self, val):
        self.val=val
    def __add__(self,other):
        return self.val+other.val
    def __sub__(self,other):
        return self.val-other.val
ob1=Arithmetic(10)
ob2=Arithmetic(20)
print(ob1+ob2)
print(ob1-ob2)
#indexing and updation
class Collection:
    def __init__(self,val):
        self.list1=val
    
    def __getitem__(self,index):
        return self.list1[index]
    
    def __setitem__(self,index,new):
        self.list1[index]=new

    def __len__(self):
        return len(self.list1)
    
class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    #to print string when we print object
    def __str__(self):
        return f"name is {self.name}, age is {self.age}"
    
    def __repr__(self):
        return f"name is {self.name}, age is {self.age}"
    
ob1=Collection([10,20,30])
print(ob1[-1])
ob1[0]=100
print(ob1.list1)
print(len(ob1))
ob2=Student("Ram",21)
print(ob2)
ob2
