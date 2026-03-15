#f_string:
class Employee:
    def __init__(self,eid,name,addr,salary,pno):
        self.eid=eid
        self.name=name
        self.addr=addr
        self.salary=salary
        self.pno=pno
       #object address:  print(self)
        # print(f'Employee with name {self.name} is regirtered sucessfully')
e1=Employee(1,'Sonu','Noida','5lpa',7890654230)
e2=Employee(2,'Soni','ra78 -noida','5lpa',8990654320)
e3=Employee(3,'Kavya','New Delhi','9lpa',67890654320)
emp_list=[e1,e2,e3]
for emp in emp_list:
    # print(emp.name,emp.eid,emp.addr,emp.salary,emp.pno)
    print(f'Employee name: {emp.name} \nEmployee address: {emp.addr} ')
    print('*'*25)
#reference var=class()
''' var=object referenece
class()=object'''
def show_details(emp):
    print(emp.name,emp.addr)

show_details(e1)