# class Demo:
#     def __init__(self):
#         print("This is demo class constructor")
# class Primary(Demo):
#     def __init__(self):
#         # constructor calling by usingsuper keyword
#         #super().__init__() 
#         # constructor calling by using class name keyword
#         Demo.__init__(self)
#         print("This is primary class constructor")
# ob1=Primary()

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
#o/p=>
# hfhjghujifdjgd fsdnrghjfrfjh
# hfhjghujifdjnnn nnnn gd fsdnrghjfrfjh
# hfhjghujibbbbb fdjgd fsdnrghjfrfjh
ob1=D()
