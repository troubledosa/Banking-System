from app.database import Sessionlocal
import pytest
from app.repositories.account_repository import AccountRepository
from app.services.account_service import AccountService
from app.models import UserModel, AccountModel, TransactionModel
from app.repositories.transaction_repository import TransactionRepository
from app.services.transfer_service import TransferService
from unittest.mock import Mock


def test_deposit():
    session = Sessionlocal()

    repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    service = AccountService(repository, transaction_repository, session)

    account = repository.create_account(
        user_id=1,
        balance=1000
    )

    result = service.deposit(account.id, 500)

    assert result[0].balance == 1500
    assert result[1] == "Operation is done"

    session.close()

def test_deposit_invalid_amount():
    session = Sessionlocal()

    repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    service = AccountService(repository, transaction_repository, session)

    account = repository.create_account(
        user_id = 2,
        balance = 1000
    )

    result = service.deposit(account.id, -500)
    assert result == "Invalid operation"

    account_from_db = repository.find_by_id(account.id)

    assert account_from_db.balance == 1000
    session.close()

def test_deposit_account_not_found():
    session = Sessionlocal()

    repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    service = AccountService(repository, transaction_repository, session)
    
    result = service.deposit(99999, -500)

    assert result == "Account not found"
    session.close()

def test_withdraw():
    session = Sessionlocal()

    repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    service = AccountService(repository, transaction_repository, session)
    account = repository.create_account(
        user_id=1,
        balance=1000
    )

    result = service.withdraw(account.id, 300)

    assert result.balance == 700
    session.close()

def test_withdraw_insufficient_funds():
    session = Sessionlocal()

    repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    service = AccountService(repository, transaction_repository, session)

    account = repository.create_account(user_id = 10, balance = 100)

    result = service.withdraw(account.id, 200)
    assert result == "Insufficient funds"

    account_from_db = repository.find_by_id(account.id)
    assert account_from_db.balance == 100

    session.close()

def test_withdraw_invalid_amount():
    session = Sessionlocal()

    repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    service = AccountService(repository, transaction_repository, session)
    
    account = repository.create_account(user_id = 10, balance = 100)
    
    result1 = service.withdraw(account.id, -500)
    assert result1 == "Invalid operation"
    result2 = service.withdraw(account.id, 0)
    assert result2 == "Invalid operation"

    account_from_db = repository.find_by_id(account.id)
    assert account_from_db.balance == 100

    session.close()

def test_deposit_creates_transaction():
    session = Sessionlocal()

    repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    service = AccountService(repository, transaction_repository, session)

    account = repository.create_account(
        user_id = 1,
        balance = 2000
    )

    result = service.deposit(account.id, 500)

    transactions = (
        session.query(TransactionModel)
        .filter_by(account_id=account.id)
        .all()
    )

    assert result[0].balance == 2500
    assert len(transactions) == 1
    assert transactions[0].transaction_type == "Deposit"
    assert transactions[0].amount == 500

    session.close()

def test_withdraw_create_transaction():
    session = Sessionlocal()
    
    repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)
    
    service = AccountService(repository, transaction_repository, session)
    
    account = repository.create_account(
            user_id = 1,
            balance = 2000
        )
    
    result = service.withdraw(account.id, 500)

    transactions = (
        session.query(TransactionModel)
        .filter_by(account_id = account.id)
        .all()
    )

    assert result.balance == 1500
    assert len(transactions) == 1
    assert transactions[0].transaction_type == "Withdraw"
    assert transactions[0].amount == 500

def test_transfer():
    session = Sessionlocal()

    repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    service = TransferService(repository, transaction_repository, session)

    account1 = repository.create_account(user_id = 3, balance = 1000)
    account2 = repository.create_account(user_id = 4, balance = 500)
    
    service.transfer(account1.id, account2.id, 300)

    account1 = repository.find_by_id(account1.id)
    account2 = repository.find_by_id(account2.id)

    assert account1.balance == 700
    assert account2.balance == 800

    session.close()

def test_transfer_creates_transaction():
    session = Sessionlocal()

    repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    service = TransferService(repository, transaction_repository, session)

    account1 = repository.create_account(user_id = 3, balance = 1000)
    account2 = repository.create_account(user_id = 4, balance = 500)

    service.transfer(account1.id, account2.id, 300)

    account1 = repository.find_by_id(account1.id)
    account2 = repository.find_by_id(account2.id)

    assert account1.balance == 700
    assert account2.balance == 800

    from_transaction = (
        session.query(TransactionModel)
        .filter_by(account_id = account1.id)
        .all()
    )

    assert len(from_transaction) == 1
    assert from_transaction[0].transaction_type == "Withdraw"
    assert from_transaction[0].amount == 300

    to_transaction = (
        session.query(TransactionModel)
        .filter_by(account_id = account2.id)
        .all()
    )

    assert len(to_transaction) == 1
    assert to_transaction[0].transaction_type == "Deposit"
    assert to_transaction[0].amount == 300


def test_fake_transaction():
    session = Sessionlocal()

    repository = AccountRepository(session)
    transaction_repository = Mock()
    transaction_repository.create_transaction.side_effect = Exception("Database error")


    service = TransferService(repository, transaction_repository, session)

    account1 = repository.create_account(user_id = 3, balance = 1000)
    account2 = repository.create_account(user_id = 4, balance = 500)
    with pytest.raises(Exception, match = "Database error"):    
        service.transfer(account1.id, account2.id, 300)
    
    account1 = repository.find_by_id(account1.id)
    account2 = repository.find_by_id(account2.id)
    
    assert account1.balance == 1000
    assert account2.balance == 500    