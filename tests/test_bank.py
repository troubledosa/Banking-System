from app.services.bank import Bank
from app.models.account import BankAccount

def test_add_account():
    bank = Bank()
    account = BankAccount(1000, "wewe")

    bank.add_account(account)
    assert account in bank.accounts

def test_find_acc():
    bank = Bank()
    account1 = BankAccount(50, "fd")
    account2 = BankAccount(30, "gfgf")
    account3 = BankAccount(40, "gkfkf")

    bank.add_account(account1)
    bank.add_account(account2)
    bank.add_account(account3)


    assert bank.find_account("fd") == account1

def test_find_nonexistent_account():
    bank = Bank()
    account = BankAccount(400, "fd")
    bank.add_account(account)

    assert bank.find_account("Ivan") is None


def test_transfer():
    bank = Bank()
    account1 = BankAccount(1000, "Nikita")
    account2 = BankAccount(500, "Ksusha")
    bank.add_account(account1)
    bank.add_account(account2)
    bank.transfer("Nikita", "Ksusha", 300)

    assert account1.balance == 700
    assert account2.balance == 800

def test_invalid_transfer():
    bank = Bank()
    account1 = BankAccount(1000, "Nikita")
    account2 = BankAccount(500, "Ksusha")
    bank.add_account(account1)
    bank.add_account(account2)
    result = bank.transfer("Nikita", "Ksusha", 1500)

    assert account1.balance == 1000
    assert account2.balance == 500
    assert result == "Error: Invalid amount"

def test_sender_not_found():
    bank = Bank()
    account1 = BankAccount(1000, "Nikita")
    account2 = BankAccount(500, "Ksusha")
    bank.add_account(account1)
    bank.add_account(account2)

    result = bank.transfer("Ivan", "Ksusha", 100)
    assert account1.balance == 1000
    assert account2.balance == 500
    assert result == "Sender account not found"

def test_receiver_not_found():
    bank = Bank()
    account1 = BankAccount(1000, "Nikita")
    account2 = BankAccount(500, "Ksusha")
    bank.add_account(account1)
    bank.add_account(account2)

    result = bank.transfer("Nikita", "Ivan", 100)
    assert account1.balance == 1000
    assert account2.balance == 500
    assert result == "Receiver account not found"