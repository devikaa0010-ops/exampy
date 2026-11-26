class BankAccount:
       def __init__(self,acc_no,name,acc_type,balance):
             self.acc_no=acc_no
             self.name=name
             self.acc_type=acc_type
             self.balance=balance
             
       def deposit(self,amount):
            self.balance+=amount
            print("current balance=",self.balance)
              
               
       def withdraw(self,amount):
             if amount<=self.balance:
                 self.balance-=amount
                 print("current balance=",self.balance)
             else:
                print("insufficient balance:")
                  
       def display(self):
           print("\nAccount details")
           print("Account number:",self.acc_no)
           print("Account holder:",self.name)
           print("Account type:",self.acc_type)
           print("Balance:",self.balance)
           
acc_no=input("Enter account number:")
name=input("Enter account holder name:")
acc_type=input("Enter account type:")
balance=int(input("Enter account balance:"))

account=BankAccount(acc_no,name,acc_type,balance)
deposit_amt=int(input("Enter amount to deposit:"))
account.deposit(deposit_amt)
withdraw_amt=int(input("Enter amount to withdraw:"))
account.withdraw(withdraw_amt)

