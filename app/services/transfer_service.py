from sqlalchemy.orm import Session
import logging
from app.repositories.account_repository import AccountRepository
from app.repositories.transaction_repository import TransactionRepository


logger = logging.getLogger(__name__)


class TransferService():
    def __init__(self, account_repository: AccountRepository, transaction_repository: TransactionRepository, session: Session):
        self.account_repository = account_repository
        self.transaction_repository = transaction_repository
        self.session = session

    def transfer(self, from_account_id: int, to_account_id: int, amount: float):
        from_account = self.account_repository.find_by_id(from_account_id)
        
        if from_account is None:
            return "Sender account not found"

        to_account = self.account_repository.find_by_id(to_account_id)

        if to_account is None:
            return "Receiver account not found"

        if amount <= 0:
            return "Invalid operation"
        if amount > from_account.balance:
            logger.warning(
                "Insufficient funds: account = %s, amount = %s",
                from_account_id,
                amount
            )
            return "Insufficient funds"

        try:
            updated_from = self.account_repository.update_balance(
                from_account_id,
                from_account.balance - amount
            )

            updated_to = self.account_repository.update_balance(
                to_account_id,
                to_account.balance + amount
            )

            self.transaction_repository.create_transaction(
                from_account_id,
                "Withdraw",
                amount
            )

            self.transaction_repository.create_transaction(
                to_account_id,
                "Deposit",
                amount
            )
            self.session.commit()
        except Exception:
            self.session.rollback()
            logger.error(
                "Transfer failed: from_account_id = %s, to_account_id = %s, amount = %s",
                from_account_id,
                to_account_id,
                amount
            )
            
            raise

        logger.info(
            "Transfer done: from_account_id = %s, to_account_id = %s, amount = %s",
            from_account_id,
            to_account_id,
            amount
        )
        return updated_from, updated_to, "Transfer is done"

                