from app.models.credit_account import CreditAccount
from app.models.account import BankAccount

def test_credit_account():
    creditACC = CreditAccount(1000, "Carti", 5000)
    creditACC.withdraw(3000)

    assert creditACC.balance == -2000

def test_credit_limit():
    creditACC = CreditAccount(1000, "wewe", 5000)
    result = creditACC.withdraw(6001)

    assert result == "Error: Credit limit don't allow you do this operation"
    assert creditACC.balance == 1000

def test_credit_limit_boundary():
    creditaccount = CreditAccount(1000, "wewe", 5000)
    creditaccount.withdraw(6000)
    assert creditaccount.balance == -5000

def test_different_withdraw():
    bank = BankAccount(1000, "wewe")
    credit = CreditAccount(1000, "ewew", 5000)
    bank_result = bank.withdraw(1500)
    credit_result = credit.withdraw(1500)

    assert bank_result == "Error: Invalid amount"
    assert bank.balance == 1000

    assert credit_result is None
    assert credit.balance == -500