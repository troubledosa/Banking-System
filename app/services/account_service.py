from sqlalchemy.orm import Session
import logging
from app.repositories.account_repository import AccountRepository
from app.repositories.transaction_repository import TransactionRepository 

logger = logging.getLogger(__name__)


class AccountService:

    def __init__(self, repository: AccountRepository, transaction_repository: TransactionRepository, session: Session):
        self.repository = repository
        self.transaction_repository = transaction_repository
        self.session = session

    def deposit(self, account_id: int, amount:float):
        account = self.repository.find_by_id(account_id)
        if account is None:
            return "Account not found"

        if amount <= 0:
            return "Invalid operation"
        new_account = self.repository.update_balance(
            account_id, 
            account.balance + amount
        )
        self.transaction_repository.create_transaction(account.id, "Deposit", amount)

        self.session.commit()

        logging.info(
            "Deposit completed: account=%s, amount=%s",
            account_id,
            amount
        )
        return new_account, "Operation is done"

    def withdraw(self, account_id: int, amount:float):
        account = self.repository.find_by_id(account_id)
        if account is None:
            return "Account not found"

        if amount <= 0:
            return "Invalid operation"
        if amount > account.balance:
            logger.warning(
                "Insufficient funds: account=%s, amount=%s",
                account_id,
                amount
            )
            return "Insufficient funds"
        new_balance = self.repository.update_balance(account_id, account.balance - amount)
        self.transaction_repository.create_transaction(account.id, "Withdraw", amount)

        self.session.commit()
        logging.info(
            "Withdraw completed: account=%s, amount=%s",
            account_id,
            amount
        )
        return new_balance