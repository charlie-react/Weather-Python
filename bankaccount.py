class BalanceError(Exception):
    pass

class BankAccount():
    def __init__(self,initialAmount,accountName):
        self.balance = initialAmount
        self.name= accountName
        print(f"\nAccount '{self.name}' created.\nBalance is ${self.balance:.2f}.")
        
    def getBalance(self):
        print(f"\nAccount '{self.name}'.Balance is ${self.balance:.2f}.")
    def deposit(self,amount):
        self.balance = self.balance + amount
        print("\nDeposit complete.") 
        self.getBalance()   
    def viableTransaction(self,amount):
        if self.balance >= amount:
            return  
        else:
            raise BalanceError("Insufficient funds for this transaction.")   
    def withdrawal(self,amount):
        try:        
            self.viableTransaction(amount)
            self.balance = self.balance - amount
            print(f"Withdrawal successful.")
            self.getBalance()
        except BalanceError as error:
            print(f"Withdrawal issue:{error}")
    def transfer(self,amount,recipient):
        try:
            self.viableTransaction(amount)
            self.withdrawal(amount)
            recipient.deposit(amount)
            print(f"You have successfully transferred ${amount:.2f} to {recipient.name}.✅")
     
        except BalanceError as error:
            print(f"Balance Error:{error}")
               
class InterestRewardsAcct(BankAccount):
    def deposit(self,amount):
        self.balance = self.balance +(amount * 1.05)
        print("Deposit complete")
        self.getBalance()
class SavingsAcct(InterestRewardsAcct):
    def __init__(self, initialAmount, accountName):
        super().__init__(initialAmount, accountName)
        self.fee = 5
    def withdrawal(self, amount):   
        try:
            self.viableTransaction(amount + self.fee)
            self.balance = self.balance -(amount+self.fee)
            print("\nWithdrawal Complete.")
            self.getBalance()
        except BalanceError as error:
            print(f"Withdrawal Error:{error}")    
                    