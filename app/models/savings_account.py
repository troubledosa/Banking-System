from .account import BankAccount
from .transaction import Transaction

class SavingsAccount(BankAccount):
    def __init__(self, balance, owner, interest_rate):
        super().__init__(balance, owner)
        self.interest_rate = interest_rate
    def interest_add(self):
        interest = (self._balance * self.interest_rate) / 100
        self._balance += interest
        self.transactions.append(Transaction("Interest", interest))