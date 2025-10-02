class Bank:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposit is {amount}. New balance is {self.balance}")
        else:
            print("Deposit amount must be positive!")
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdraw is {amount}. New balance is {self.balance}")
        elif amount < 0:
            print("Withdraw must be positive!")
        elif amount > self.balance:
            print("Withdrawal denied! Not enough funds.")
    def __str__(self):
        return f"Account owner: {self.owner}, Balance: {self.balance}"


name = input("Enter the name: ")
balance = float(input("Enter the balance: "))
acc1 = Bank(name, balance)

deposit = float(input("Deposit is: "))
acc1.deposit(deposit)

withdraw = float(input("Withdraw is "))
acc1.withdraw(withdraw)
