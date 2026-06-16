class BankAccount:
    def __init__(self):
        self.__balance =10000

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited {amount}. New balance: {self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")

    def get_balance(self):
        print(f"Current balance: {self.__balance}")
        
acc1 = BankAccount()
acc2 = BankAccount()
 
acc1.deposit(5000)
acc1.withdraw(3000)
acc1.get_balance()
 
acc2.deposit(2000)
acc2.withdraw(15000)
acc2.get_balance()
