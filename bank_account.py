class BankAccount:
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self.transactions = []
        
        if balance < 0:
            print("Balance cannot be negative, setting to 0")
            self.balance = 0
        else:    
            self.balance = balance

        
    def deposit(self, amount):
        if amount <= 0: 
            print("Invalid deposit")
        else:
            self.balance += amount
            self.transactions.append(f"Deposited {amount}")

        

    def withdraw(self, amount):
        if amount <= 0: 
            print("Amount must be greater than 0")
        elif amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrew {amount}")


            
    def show_balance(self):
        print(f"{self.owner}'s balance: {self.balance}")


    def show_history(self):
        print(f"Transaction history of {self.owner}:")
        for item in self.transactions:
            print(item)



Abi = BankAccount('Abishek', 100)
Ram = BankAccount('Rama', 500)
bad = BankAccount('Test', -500)

Abi.deposit(2000)
Ram.withdraw(200)
Abi.deposit(5000)
Abi.withdraw(2000)
Ram.withdraw(10)
Ram.deposit(100000)


Abi.show_balance()
Ram.show_balance()

Abi.show_history()
Ram.show_history()

# Test 1: valid deposit and withdrawal
acc = BankAccount('Test1', 100)
acc.deposit(2000)
acc.withdraw(500)
assert acc.balance == 1600, f"Expected 1600 but got {acc.balance}"
assert len(acc.transactions) == 2, f"Expected 2 transactions but got {len(acc.transactions)}"

# Test 2: invalid operations must change nothing
acc = BankAccount('Test2', 500)
acc.deposit(0)
acc.deposit(-50)
acc.withdraw(-100)
acc.withdraw(10000)
assert acc.balance == 500, f"Expected 500 but got {acc.balance}"
assert len(acc.transactions) == 0, f"Expected 0 transactions but got {len(acc.transactions)}"

# Test 3: accounts are independent
a = BankAccount('A', 100)
b = BankAccount('B', 100)
a.deposit(50)
assert a.balance == 150, f"Expected 150 but got {a.balance}"
assert b.balance == 100, f"Expected 100 but got {b.balance}"
assert len(b.transactions) == 0, f"Expected 0 transactions but got {len(b.transactions)}"

# Test 4: negative starting balance is set to 0
acc = BankAccount('Test4', -500)
assert acc.balance == 0, f"Expected 0 but got {acc.balance}"

print("All tests passed")

