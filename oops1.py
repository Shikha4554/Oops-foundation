class Demo:
    a=10
    b=30

ob1=Demo()
ob2=Demo()

#Acsessing properties using class
print(Demo.a)
print(Demo.b)
print('='*15)
#Accessing  properties using object
print(ob1.a)
print(ob2.b)
print('='*15)
print(ob2.a)
print(ob1.b)
#Modifying the properties using class
print('='*15)
Demo.a=True
print(Demo.a)
print(ob2.a)
print('='*15)
#Modifying the properties using object
ob1.a=False
ob2.b='s'
print(Demo.a,'😂😂')
print(Demo.b)
print(ob2.b)
print(ob1.a)