
# Parent class
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount


# Child class 1
class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        return self.balance * self.interest_rate / 100

    def display_info(self):
        print("Savings Account")
        print("Owner :", self.owner)
        print("Balance :", self.balance)
        print("Interest Rate :", str(self.interest_rate) + "%")
        print("Interest :", self.calculate_interest())


# Child class 2
class CurrentAccount(Account):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    # Override withdraw()
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.balance + self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")

        self.balance -= amount

    def display_info(self):
        print("Current Account")
        print("Owner :", self.owner)
        print("Balance :", self.balance)
        print("Overdraft Limit :", self.overdraft_limit)


# Create objects
savings = SavingsAccount("Visal", 2000, 5)
current = CurrentAccount("Dara", 2000, 500)

savings.display_info()

print()

current.display_info()

# Test deposit and withdrawal
savings.deposit(500)
current.withdraw(2200)
