from bankaccount import *

Ayo =BankAccount(1000,"Ayodeji")
Ade =BankAccount(2000,"Adedeji")

Ayo.getBalance()
Ade.getBalance()

Ade.deposit(150)
Ade.withdrawal(2000)
Ade.transfer(50,Ayo)

Dera = InterestRewardsAcct(1990,"Dera")
Dera.getBalance()
Dera.deposit(100)
Dera.withdrawal(200)
 
Jack = SavingsAcct(2000,"Jack")
Jack.deposit(100)
Jack.withdrawal(200)
