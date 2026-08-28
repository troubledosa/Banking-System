from app.models.account import BankAccount

def test_deposit():
    bankaccount = BankAccount(1000, "Pavel")
    bankaccount.deposit(500)

    assert bankaccount.balance == 1500

def test_withdraw():
    account = BankAccount(1000, "cardinparis")
    account.withdraw(300)

    assert account.balance == 700

def test_invalid_deposit():
    account = BankAccount(1000, "boss")

    assert account.deposit(-300) == "Invalid amount"
    assert account.balance == 1000

def test_invalid_withdraw_negative_amount():
    account = BankAccount(1000, "Nikita")

    assert account.withdraw(-1500) == "Error: Invalid amount"
    assert account.balance == 1000

def test_withdraw_more_than_balance():
    account = BankAccount(1000, "Nikita")

    assert account.withdraw(1500) == "Error: Invalid amount"
    assert account.balance == 1000