'''Inheritance:
It is the phinoma of transfering properties from one class to another.
the class from which the properties are tranfered is known as parent class/super class/base class.
the class to which the properties are transfered asre know as childclass/sub class/dervied class.
properties trnasfered from parent class to child class but vice versa is not true.
types:
single level inheritance: P->C
multilevel inheritance
multiple inheritance
Hierarchecal inheritance
Hybrid inheritance
'''
#---------------------------
# single level inheritance
#---------------------------
'''
class Main:
    a = 100
    b = "hello"
class Demo:
    a = 200
    b = "Bye"
class New(Demo):
    c= "This is child class"

ob1 = Main()
print(ob1.a)
print(ob1.b)
'''
#---------------------------
# multilevel inheritance:P->C1->C2->C3-----Cn
#---------------------------
'''
class First:
    a = 10
    b = 20

class Second(First):
    x= 'hii'
    y= 'Hello'

class Third(Second):
    j = True
    k = False

ob1 = Third()

print(ob1.a)
print(ob1.b)
print(ob1.x)
print(ob1.y)
print(ob1.j)
print(ob1.k)
'''
#---------------------------
# multiple inheritance:P1->C P2->C,Multiple parent class to single child class
'''P1 P2 P3 P4 .....Pn
    |  |  |  |       |
    ------------------
            |
            C'''
#---------------------------
'''
class Addition:
    @staticmethod
    def add(a,b):
        return a+b
class Substarction:
    @staticmethod
    def sub(a,b):
        return b-a
class Product:
    @staticmethod
    def pro(a,b):
        return a*b

class calculator(Addition,Substarction,Product):
    @staticmethod
    def div(a,b):
        return a/b

ob1 = calculator()
print(ob1.add(10,20))
print(ob1.sub(10,20))
print(ob1.pro(10,20))
print(ob1.div(10,20))

# Method Resolution Order (MRO):It is a order in which python looks for an attribute and method when it calls for object.
It searches inside the child class first.
It searches the parent class in a consistent manner from left to right.
class A:
    x = 0
    y = 20
class B:
    x = False
    y = "Hii"
class C:
    x = "Red flag"
    y = "Green flag"

class Child(B,C,A):
   pass
ob1 = Child()
print(ob1.x)
print(ob1.y)

'''

#---------------------------
# Hierarchecal inheritance
'''P
----------------
|   |   |      |
C1  C2  C3....Cn'''
#---------------------------

'''
class Parent:
    s  = "This is parent class"

class A(Parent):
    a = "Hii"

class B(Parent):
    b = "Hello"

ob1 = A()
ob2 = B()

print(ob1.s)
print(ob1.a)

print(ob2.s)
print(ob2.b)

'''
#---------------------------
# Hybrid inheritance
'''It is the combination of two or more then 
   two types of inheritence

              P
              |
  --------------------------
  |           |            |
  C           C            C
  |           |            |
  --------------------------
              C
'''
#---------------------------

class Upper:
    @staticmethod
    def uppercase():
        res = ''
        for i in range(ord('A'),ord('Z')+1):
            res += chr(i)
        return res

class Alpha(Upper):
    @staticmethod
    def lowercase():
        res = ''
        for i in range(ord('a'),ord('z')+1):
            res += chr(i)
        return res

class Numbers:
    @staticmethod
    def digits():
        res = ''
        for i in range(10):
            res += str(i)
        return res
    

class Characters(Alpha,Numbers):
    @staticmethod
    def special_chars():
        res = ''
        for i in range(33,127):
            if not(chr(i).isalnum()):
                res += chr(i)
        return res
    
ob1 = Characters()
print(ob1.uppercase())
print(ob1.lowercase())
print(ob1.digits())
print(ob1.special_chars())
    
