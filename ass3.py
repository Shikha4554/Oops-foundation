class Bank:
    b_branch='Noida'
    b_name='SBI'
    b_manager='Mr Sk Verma'
    b_No_of_Employee=56
    def __init__(self,ename,salary,post):
        self.ename=ename
        self.salary=salary
        self.post=post
e1=Bank('Ms Naina Khosla',70000,'PO')
e2=Bank('Mr Ram Singh',25000,'Guard')
e3=Bank('Satish Mishra',50000,'Receipt_Counter')
print(Bank.b_branch)
print(Bank.b_manager)
print(Bank.b_No_of_Employee)
print(Bank.b_name)
print(e1.ename,e1.salary,e1.post)
print(e2.ename,e2.salary,e2.post)
print(e3.ename,e3.salary,e3.post)