from app.models.savings_account import SavingsAccount

def test_interest():
    saving_acc = SavingsAccount(1000, "wewe", 10)
    saving_acc.interest_add()

    assert saving_acc.balance == 1100

def test_interest_transaction():
    save_acc = SavingsAccount(1000, "wewe", 10)
    save_acc.interest_add()
    
    assert save_acc.transactions[0].transaction_type == "Interest"
    assert save_acc.transactions[0].amount == 100