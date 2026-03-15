class Bank:
    bname='SBI'
    loc='Noida'
    ifsc='SBINOO1'
    bmanager='MR X'
    def __init__(self,name,addr,bal,Upin):
        self.name=name
        self.addr=addr
        self.bal=bal
        self.Upin=Upin
    @ classmethod
    def bank_deatils(cls):
        print(f"Bank name:{cls.bname}")
        print(f"Location :{cls.loc}")
        print(f"IFSC :{cls.ifsc}")
    @classmethod
    def change_loc(cls):
        cls.loc=input("Enter the new location:")
        print("location is changed sucessfully")
        #call inside the method
    def show_details(self):
        print(self.name)
        print(self.addr)
        print(self.bal)
        print("Details shown sucessfully")
    def modify_details(self):
        self.addr=input("Enter the new adress")
        self.show_details()
    @staticmethod
    def pin():
        pin=int(input("Enter pin"))
        return pin
    @staticmethod
    def get_amount():
        amount=int(input("Enter the amount : "))
        return amount
    def deposite(self):
        pin=self.pin()
        if self.Upin==pin:
            amount=self.get_amount()
            self.bal+=amount
            print("Deposited sucessfully")
            print(f'Available balane :{self.bal}')
        else:
            print("Invalid pin, please enter correct pin")
    def withdraw(self):
        pin=self.pin()
        if self.Upin==pin:
            amount=self.get_amount()
            if self.bal>=amount:
                self.bal-=amount
                print("Withdraw sucessfully")
                print(f"Availabe balance:{self.bal}")
            else:
                print("Insufficient balance")
        else:
            print("Invalid pin, please enter correct pin")
a1=Bank("Ramya Mittal",'Bhopal',56700,5678)
# a2=Bank("Suresh Sahani","Noida",9000000,7890)
# a1.get_amount()
# Bank.get_amount()
while True:
    print('''1- for customer details
          2- For change address
          3- For deposite
          4- For withdraw amount
          5- Exit''')
    choice=int(input("Enter choice"))
    if choice==1:
        a1.bank_deatils()
    elif choice==2:
        a1.show_details()
    elif choice==3:
        a1.deposite()
    elif choice==4:
        a1.withdraw()
    elif choice==5:
        print("Thank you")
        break
    else:
        print("Invalid choice entered")

'''static method work as helper function or utility function'''