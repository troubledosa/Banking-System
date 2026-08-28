from .transaction import Transaction

class BankAccount():
    def __init__(self, balance: int, owner: str):
        self._balance = balance
        self.owner = owner
        self.transactions = []

    def deposit(self, amount:int):
        if amount <= 0:
            return "Invalid amount"
        self._balance += amount
        self.transactions.append(Transaction("Deposit", amount))

    def withdraw(self, amount:int):
            if amount > self._balance or amount <= 0:
                return "Error: Invalid amount"
            self._balance -= amount
            self.transactions.append(Transaction("Withdraw", amount))

    def show_transactions(self):
        for transactions in self.transactions:
            print(transactions)

    def get_transactions(self):
        return self.transactions
        
    def find_transaction(self, transaction_id):
        for transaction in self.transactions:
            if transaction.id == transaction_id:
                return transaction
        return None
    
    def get_balance(self):
        print(f"Your balance: {self._balance}")

    def __str__(self):
        return f"Owner: {self.owner}, Balance: {self._balance}, Transactions:"

    @property
    def balance(self):
        return self._balance