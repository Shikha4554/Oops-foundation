# constructor chaining by using super()
'''It ia a process of calling parent class constructor inside the child class constructor.
Two ways to perform constructor chaining->
#super()
#By using class name
'''
#constructor chaning by super keyword
'''
class Parent:
    def __init__(self):
        psss
class child(Parent):
    def __init__(self):
        super().__init__()'''
#constructor chaning by class name
'''
class Parent:
    def __init__(self):
        psss
class child(parent):
    def __init__(self):
        Parent().__init__(self)'''
#constructor chaning by super keyword
class GraminBank:
    def __init__(self,name,addr):
        self.name=name
        self.addr=addr
class SBI(GraminBank):
    def __init__(self, name,addr,email,phno):
        super().__init__(name,addr)
        self.email=email
        self.phno=phno
c1=SBI('Sandy',"noida","s@gmail.com",7985426780)
print(c1.name,c1.addr,c1.email,c1.phno)

#constructor chaning by class name 
class GraminBank:
    def __init__(self,name,addr):
        self.name=name
        self.addr=addr
class SBI(GraminBank):
    def __init__(self, name,addr,email,phno):
        GraminBank.__init__(self,name,addr)
        self.email=email
        self.phno=phno
c1=SBI('Sandy',"noida","s@gmail.com",7985426780)
print(c1.name,c1.addr,c1.email,c1.phno)

#when we should use class name
class A:
    def __init__(self):
        print("hfhjghujifdjgd fsdnrghjfrfjh")
class B:
    def __init__(self):
        print("hfhjghujifdjnnn nnnn gd fsdnrghjfrfjh")
class C:
    def __init__(self):
        print("hfhjg bbb nnhujifdjgd fsdnrghjfrfjh")
class D(A,B,C):
    def __init__(self):
        A.__init__(self)
        B.__init__(self)
        print("hfhjghujibbbbb fdjgd fsdnrghjfrfjh")
'''
when we need to access the constructor of particular class'''
# '''
# class Demo:
#     def __init__(self):
#         print("This is Demo class constructor")


# class Primary(Demo):
#     def __init__(self):
#         Demo.__init__(self)
#         print("This is Primary class constructor")

# ob1 = Primary()
# '''
# # constructor calling by using class

# class A:
#     def __init__(self):
#         print("This is the constructor of class A")

# class B:
#     def __init__(self):
#         print("This is the constructor of class B")
# class C:
#     def __init__(self):
#         print("This is the constructor of class C")

# class Main(A,B,C):
#     def __init__(self):
#         C.__init__(self)
# ob1 = Main()