#Single inheritance
#Multilevel inheritance
#Multiple inheritance
class Addition:
    @staticmethod
    def add(a,b):
        return a+b
class Substraction:
    @staticmethod
    def sub(a,b):
        return b-a
class Product:
    @staticmethod
    def prod(a,b):
        return a*b
class Divison:
    @staticmethod
    def div(a,b):
        return a//b
class calculator(Addition,Substraction,Product,Divison):
    print("Results are:")
    # @staticmethod
    # def div(a,b):
    #     return a//b
a1=calculator()
print(a1.add(2,3))
print(a1.sub(3,4))
print(a1.prod(4,5))
print(a1.div(7,8))

class A:
    x=50
    y=90
class B:
    x=40
    y=20
class C(B,A):
    pass
a2=C()
print(a2.x)
print(a2.y)
#MRO
#Hierarchical Inheritance:
class Parent:
    s='This ia parent class'
class A(Parent):
    a="Hii"
class B(A):
    b="Hello"

ob1=A()
ob2=B()
print(ob1.s)
print(ob2.a)
print(ob2.s)
