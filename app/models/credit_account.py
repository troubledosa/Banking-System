from .account import BankAccount
from .transaction import Transaction

class CreditAccount(BankAccount):
    def __init__(self, balance, owner, credit_limit):
        super().__init__(balance, owner)
        self.credit_limit = credit_limit

    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid amount"
        if (self._balance - amount >= -self.credit_limit):
            self._balance -= amount
            self.transactions.append(Transaction("Withdraw", amount))
        else:
            return "Error: Credit limit don't allow you do this operation"
