class Account():
    #properties
    actnum:int
    name:str
    location:str
    bank:str
    branch:str
    balance:float
    def deposit(self,actnum,amttodeposit):
        self.balance = self.balance +amttodeposit
        return self.balance    
    def withdraw(self,actnum,amttowithdraw):
        self.balance = self.balance -amttowithdraw
        return self.balance
myact1=Account()
myact1.actnum=1001
myact1.name="Alice"
myact1.location="Bangalore"
myact1.bank="SBI"
myact1.branch="MG Road"
myact1.balance=0    
balance = myact1.deposit(myact1.actnum,10000)
print("Ist time deposit....balance is ",balance)
balance = myact1.deposit(myact1.actnum,20000)
print("2nd time deposit....balance is ",balance)
balance = myact1.withdraw(myact1.actnum,5000)
print("1st time withdraw....balance is ",balance)

