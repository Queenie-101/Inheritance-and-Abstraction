from abc import ABC, abstractmethod
#main class
class ATM(ABC):
    @abstractmethod
    def deposit(self,amount):
        pass
    @abstractmethod
    def withdraw(self,amount):
        pass
    @abstractmethod
    def check_balance(self):
        pass
 #inheritance
class MyATM(ATM):
    #constructor
    def __init__(self):
        self.balance=0
    def deposit(self,amount):
        self.balance+=amount
        print(f"Deposited:{amount}.New balance:{self.balance}")
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print(f"Withdrew:{amount}.New balance:{self.balance}")
        else:
            print("Insufficient funds!")
    def check_balance(self):
        print(f"current balance:{self.balance}")
#main meaning
#create an object
atm=MyATM()
while True:
    #display the atm menu
    print("\n====ATM Menu====")
    print('1.Deposit')
    print('2.Withdraw')
    print('3.Check balance')
    print('4.Exit')
    choice=input("Enter your Choice:")
    if choice=="1":
       amount=int(input("Enter the amount to deposit:"))
       atm.deposit(amount)
    elif choice=="2":
        amount=int(input("Enter the amount to withdraw:"))
        atm.withdraw(amount)
    elif choice=="3":
        atm.check_balance()
    elif choice=="4":
        print("Thank you for using the ATM.")
        break
    else:
        print("Invalid option, please try again")