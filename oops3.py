class Employee:
    def __init__(self):
        '''in case of user input we don't have to take argument'''
        # self.eid=eid
        # self.name=name
        # self.addr=addr
        # self.salary=salary
        # self.pno=pno
        #user input
        self.eid=eval(input("Enter employee id"))
        self.name=eval(input("Enter employee name"))
        self.addr=eval(input("Enter employee address"))
        self.salary=eval(input("Enter employee salary"))
        self.pno=eval(input("Enter employee phone number"))
# e1=Employee(1,'Ron','d079 -noida','7lpa',7890654320)
e1=Employee()
e2=Employee()
e3=Employee()
print(e1.name,e1.eid,e1.addr,e1.salary,e1.pno, sep='\n')
print('*'*25)
# e2=Employee(2,'Soni','ra78 -noida','5lpa',8990654320)
print(e2.name,e2.eid,e2.addr,e2.salary,e2.pno, sep='\n')
print('*'*25)
# e3=Employee(3,'Kavya','New Delhi','9lpa',67890654320)
print(e3.name,e3.eid,e3.addr,e3.salary,e3.pno, sep='\n')