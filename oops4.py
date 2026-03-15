class Bank:
    bname='SBI'
    loc='Noida'
    ifsc='SBINOO1'
    bmanager='MR X'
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
        cls.bank_deatils()
    def __init__(self,name,addr,bal):
        self.name=name
        self.addr=addr
        self.bal=bal
    def show_details(self):
        print(self.name)
        print(self.addr)
        print(self.bal)
        print("Details shown sucessfully")
    def modify_details(self):
        self.addr=input("Enter the new adress")
        self.show_details()
#class method=>
#c1=Bank()
#Bank.change_loc()
#Bank.bank_deatils()
#object method=>
c1=Bank('Rita piramal','Mumbai',60000000000)
c1.modify_details()
#c1.show_details()