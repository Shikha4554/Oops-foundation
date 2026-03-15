#methodchaing
'''
process of calling multiple methpd method by using a single in a
single line of expression
In order to schive method chaining the methods present inside the class should return 
bject reference/self
#synatx:------------------------------------------
        |obj.method1().method2().-------methodn()|
        ------------------------------------------
'''
class Person:
    def __init__(self):
        self.name=None
        self.age=None
    
    def person_name(self):
        self.name=input("Enter your name: ")
        return self

    def person_age(self):
        self.age=int(input("Enter age"))
        return self #self contain objname/objaddr, that's why self is modetory
    
    def show(self):
        print(f"name is {self.name} and age is {self.age}")
        return self # we can avoid it because it is end.

ob1=Person()
ob1.person_name().person_age().show()
