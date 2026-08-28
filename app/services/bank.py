class Bank():
    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def find_account(self, owner):
        for account in self.accounts:
            if account.owner == owner:
                return account
        return None
    
    def transfer(self, from_owner, to_owner, amount):
        from_account = self.find_account(from_owner)
        to_account = self.find_account(to_owner)
        if from_owner == to_owner:
            return "Cannot transfer to the same account"
        if from_account is None:
            return "Sender account not found"
        if to_account is None:
            return "Receiver account not found"
        result = from_account.withdraw(amount)
        if result is not None:
            return result
        to_account.deposit(amount)